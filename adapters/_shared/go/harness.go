// Package harness answers the jobs in adapters/PROTOCOL.md using a map of functions, one for each op.
package harness

import (
	"bufio"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"os"
)

type Job struct {
	ID       int    `json:"id"`
	Op       string `json:"op"`
	Version  string `json:"version"`
	Purpose  string `json:"purpose"`
	Payload  string `json:"payload"`
	Footer   string `json:"footer"`
	Implicit string `json:"implicit"`
	Token    string `json:"token"`
	KeyHex   string `json:"key"`
	Pem      string `json:"pem"`
}

func (j Job) Key() []byte {
	key, err := hex.DecodeString(j.KeyHex)
	if err != nil {
		panic(err)
	}
	return key
}

// Feature is such as "v4.local".
func (j Job) Feature() string { return j.Version + "." + j.Purpose }

type Answer map[string]any

var Unsupported = errors.New("unsupported")

func Token(token string, err error) (Answer, error) { return Answer{"token": token}, err }

func answer(job Job, ops map[string]func(Job) (Answer, error)) (result Answer) {
	defer func() {
		if problem := recover(); problem != nil {
			result = Answer{"error": fmt.Sprintf("panic: %v", problem)}
		}
		result["id"] = job.ID
	}()
	op, ok := ops[job.Op]
	if !ok {
		return Answer{"error": "no " + job.Op, "unsupported": true}
	}
	result, err := op(job)
	if err != nil {
		return Answer{"error": err.Error(), "unsupported": errors.Is(err, Unsupported)}
	}
	return result
}

func Serve(ops map[string]func(Job) (Answer, error)) {
	input := bufio.NewScanner(os.Stdin)
	input.Buffer(nil, 16<<20)
	for input.Scan() {
		var job Job
		if err := json.Unmarshal(input.Bytes(), &job); err != nil {
			panic(err)
		}
		line, err := json.Marshal(answer(job, ops))
		if err != nil {
			panic(err)
		}
		fmt.Println(string(line))
	}
}
