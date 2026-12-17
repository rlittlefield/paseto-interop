using System.Text.Json;

/// <summary>Answers the jobs in adapters/PROTOCOL.md.</summary>
public static class Harness
{
    public record Job(int Id, string Op, string Version, string Purpose, string Type, string Payload,
        string Footer, string Implicit, string Token, string Paserk, string Key, string Public)
    {
        public byte[] RawKey => Convert.FromHexString(Key);

        /// <summary>Such as "v4.local", or for PASERK jobs the version and the type.</summary>
        public string Feature => $"{Version}.{Type ?? Purpose}";
    }

    public class Unsupported(Job job) : Exception($"no {job.Op} for {job.Feature}");

    static readonly JsonSerializerOptions Options = new() { PropertyNameCaseInsensitive = true };

    public static void Serve(Func<Job, Dictionary<string, object>> run)
    {
        while (Console.In.ReadLine() is { } line)
        {
            var job = JsonSerializer.Deserialize<Job>(line, Options)!;
            Dictionary<string, object> answer;
            try
            {
                answer = run(job);
            }
            catch (Exception problem)
            {
                var cause = problem.InnerException is { } inner ? $" ({inner.Message})" : "";
                answer = new() { ["error"] = $"{problem.GetType().Name}: {problem.Message}{cause}" };
                if (problem is Unsupported) answer["unsupported"] = true;
            }
            answer["id"] = job.Id;
            Console.Out.WriteLine(JsonSerializer.Serialize(answer));
        }
    }
}
