Review the Apache access log located at `/app/access.log`, summarize the required information, and save the results in `/app/report.json` as valid JSON.

The generated report must meet the following requirements:

1. The file `/app/report.json` must exist and contain a valid JSON object with only these three fields: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be an integer representing the total number of non-empty log entries in `/app/access.log`.
3. `unique_ips` must be an integer representing the number of unique client IP addresses. The client IP is the first whitespace-separated value in each log entry.
4. `top_path` must be the request target that appears most often in the quoted HTTP request section of the log. Extract it exactly as it appears between the HTTP method and the protocol.
