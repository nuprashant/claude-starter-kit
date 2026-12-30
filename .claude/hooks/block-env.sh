#!/bin/bash
# PreToolUse: refuse .env, .env.local and similar files.
# If the input can't be read (or jq is missing), block instead of letting it through.
input=$(cat)
target=$(echo "$input" | jq -er '.tool_input | (.file_path // "") + " " + (.command // "")') || {
  echo "Blocked: the .env hook could not read its input. Is jq installed?" >&2
  exit 2
}
if echo "$target" | grep -Eq '(^|[^A-Za-z0-9_.])\.env([^A-Za-z0-9_]|$)'; then
  echo "Blocked: .env files hold secrets. Use the variable names, never the values." >&2
  exit 2
fi
exit 0
