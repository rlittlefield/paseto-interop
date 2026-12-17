#include <cjson/cJSON.h>
#include <errno.h>
#include <paseto.h>
#include <sodium.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char *text(const cJSON *job, const char *name) {
    const char *value = cJSON_GetStringValue(cJSON_GetObjectItem(job, name));
    return value ? value : "";
}

/* Adds a string that the library allocated to the answer, or its error. */
static void finish(cJSON *answer, const char *name, char *value) {
    if (value) {
        cJSON_AddStringToObject(answer, name, value);
        paseto_free(value);
    } else {
        cJSON_AddStringToObject(answer, "error", errno ? strerror(errno) : "rejected");
    }
}

static void run(const cJSON *job, cJSON *answer) {
    const char *op = text(job, "op"), *version = text(job, "version");
    const char *payload = text(job, "payload"), *footer = text(job, "footer");
    int local = !strcmp(text(job, "purpose"), "local");
    int encode = !strcmp(op, "encode");
    uint8_t key[64] = {0};
    size_t key_len = 0;

    if (strcmp(version, "v2") || (!encode && strcmp(op, "decode"))) {
        cJSON_AddStringToObject(answer, "error", "only v2 tokens");
        cJSON_AddTrueToObject(answer, "unsupported");
        return;
    }
    const char *hex = text(job, "key");
    if (sodium_hex2bin(key, sizeof key, hex, strlen(hex), NULL, &key_len, NULL) != 0 ||
        key_len != (encode && !local ? 64 : 32)) {
        cJSON_AddStringToObject(answer, "error", "bad key in job");
        return;
    }

    errno = 0;
    if (encode) {
        finish(answer, "token",
               (local ? paseto_v2_local_encrypt : paseto_v2_public_sign)(
                   (const uint8_t *)payload, strlen(payload), key,
                   (const uint8_t *)footer, strlen(footer)));
        return;
    }
    uint8_t *found_footer = NULL;
    size_t payload_len = 0, footer_len = 0;
    uint8_t *found = (local ? paseto_v2_local_decrypt : paseto_v2_public_verify)(
        text(job, "token"), &payload_len, key, &found_footer, &footer_len);
    if (found) {
        cJSON_AddStringToObject(answer, "footer", found_footer ? (char *)found_footer : "");
        if (found_footer) paseto_free(found_footer);
    }
    finish(answer, "payload", (char *)found);
}

int main(void) {
    if (!paseto_init()) return 1;
    char *line = NULL;
    size_t size = 0;
    while (getline(&line, &size, stdin) > 0) {
        cJSON *job = cJSON_Parse(line);
        if (!job) return 2;
        cJSON *answer = cJSON_CreateObject();
        cJSON_AddNumberToObject(answer, "id", cJSON_GetNumberValue(cJSON_GetObjectItem(job, "id")));
        run(job, answer);
        char *out = cJSON_PrintUnformatted(answer);
        puts(out);
        fflush(stdout);
        free(out);
        cJSON_Delete(answer);
        cJSON_Delete(job);
    }
    return 0;
}
