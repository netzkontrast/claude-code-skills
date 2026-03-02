# MCP SDK

This directory contains Python wrappers for interacting with configured MCP servers.
By generating an SDK based on available servers (e.g. `sqlite-explorer`), the AI agent
can write custom Python scripts to load tools, fetch data, and process/filter it
*before* outputting to `stdout`. This avoids dumping huge payloads directly into
the context window.

This corresponds to the Anthropic engineering guidelines: "Code execution with MCP".
