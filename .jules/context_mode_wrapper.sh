#!/bin/bash
# A wrapper script to route execution through context-mode.
# This ensures that large outputs are truncated, processed, and summarized
# instead of polluting the context window of the AI agent.

CMD="$@"
npx -y context-mode execute -- "$CMD"
