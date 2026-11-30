# Test Remote MCP Server

Start the server over Streamable HTTP:

```bash
uv run test-remote-mcp-server
```

The server listens on `0.0.0.0:8000`; MCP clients connect to
`http://<server-host>:8000/mcp`.

Binding to `0.0.0.0` allows network connections, but does not publish the server
to the internet by itself. For public access, deploy it on a reachable host and
put it behind HTTPS and appropriate authentication.