#!/bin/bash
# Send one prompt to a Gemini model through the Antigravity command line (agy) and save the reply to a file.
# This is how bulk reading and drafting go to Gemini's quota instead of Claude's, with no copy and paste.
#
#   research-kit/tools/gem.sh <prompt-file> <output-file> <gemini model> [timeout seconds, default 600]
#
# Fixed safety rules (route proven on 6 December 2026, added to this kit on 8 December 2026; see
# research-kit/METHOD-v2.md section 10):
# 1. Gemini models only. The Claude and GPT models that `agy models` lists are billed separately,
#    so a model name that does not start with "gemini-" is refused.
# 2. Read-only from an empty folder: --mode plan --sandbox, run inside a new empty temporary folder.
#    Trap tests (8 December 2026): asked to read a file outside the folder, run a command, write a file
#    or fetch a page, the model was refused each time or had no tool for it. The script reports whether
#    the folder is still empty. Do not add --disable-slash-commands: agy then ignores --mode plan.
# 3. No other agy option can be passed through. `agy models` lists the names, `agy usage` the quota left.
# 4. Send only public web text. The prompt file must hold nothing from client folders.
#
# The prompt file holds the whole request: the brief first, then the source text. The reply goes to the
# output file; only its size is printed, so nothing large returns to the caller's context.
# Exit codes: 0 ok, 2 usage, 3 agy missing, 4 model refused, 5 prompt too long for this system,
# anything else is agy's own exit code.
set -euo pipefail
[ $# -ge 3 ] || { echo "usage: research-kit/tools/gem.sh <prompt-file> <output-file> <gemini model> [timeout seconds]" >&2; exit 2; }
prompt_file="$1"; out="$2"; model="$3"; secs="${4:-600}"
case "$model" in
  gemini-*) ;;
  *) echo "refused: '$model' is not a Gemini model (other models in Antigravity are billed separately)" >&2; exit 4 ;;
esac
case "$secs" in ''|*[!0-9]*) echo "timeout must be a whole number of seconds" >&2; exit 2 ;; esac
[ -f "$prompt_file" ] || { echo "no prompt file: $prompt_file" >&2; exit 2; }
command -v agy >/dev/null || { echo "agy is not installed (Antigravity command line; macOS: brew install --cask antigravity-cli)" >&2; exit 3; }
# The prompt travels as one command-line argument. Linux caps one argument at 128 KiB; macOS has no such cap.
bytes=$(wc -c < "$prompt_file" | tr -d ' ')
if [ "$(uname -s)" = "Linux" ] && [ "$bytes" -gt 131000 ]; then
  echo "prompt is $bytes bytes; Linux allows at most 131072 in one argument: split the batch" >&2; exit 5
fi
mkdir -p "$(dirname "$out")"
out="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
prompt="$(cat "$prompt_file")"
empty="$(mktemp -d "${TMPDIR:-/tmp}/gem-empty.XXXXXX")"
trap 'rmdir "$empty" 2>/dev/null || true' EXIT
if (cd "$empty" && agy --print "$prompt" --output-format text --mode plan --sandbox \
      --model "$model" --print-timeout "${secs}s") > "$out.tmp" 2> "$out.err"; then
  mv "$out.tmp" "$out"; rm -f "$out.err"
  echo "ok bytes=$(wc -c < "$out" | tr -d ' ') files_left_in_empty_folder=$(ls -A "$empty" | wc -l | tr -d ' ') -> $out"
else
  code=$?; rm -f "$out.tmp"
  echo "agy failed (exit $code): $(head -c 300 "$out.err")" >&2; exit "$code"
fi
