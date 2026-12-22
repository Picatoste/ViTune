#!/usr/bin/env bash
# Harness check. Default: tools and harness state, in seconds.
#   ./init.sh --full   also runs detekt, unit tests and the debug build
set -u
cd "$(dirname "$0")" || exit 1

FAILED=0
ok()   { echo "[OK] $1"; }
warn() { echo "[WARN] $1"; }
fail() { echo "[FAIL] $1"; FAILED=1; }

case "${1:-}" in
  ""|--full) ;;
  *) echo "usage: ./init.sh [--full]"; exit 64 ;;
esac

# On Windows, python3 may be a Microsoft Store stub that exists but does not run.
PYTHON=""
for candidate in python3 python; do
  if "$candidate" -c "" >/dev/null 2>&1; then PYTHON=$candidate; break; fi
done
if [ -n "$PYTHON" ]; then
  "$PYTHON" .claude/harness/validate.py || FAILED=1
else
  fail "Python 3 not found"
fi

STUDIO_JBR="/c/Program Files/Android/Android Studio/jbr"
if [ -z "${JAVA_HOME:-}" ] && [ -d "$STUDIO_JBR" ]; then export JAVA_HOME=$STUDIO_JBR; fi
if [ -z "${ANDROID_HOME:-}" ] && [ -d "${LOCALAPPDATA:-}/Android/Sdk" ]; then
  export ANDROID_HOME="$LOCALAPPDATA/Android/Sdk"
fi

JAVA="${JAVA_HOME:+$JAVA_HOME/bin/}java"
REQUIRED_JVM=$(sed -n 's/^jvm = "\([0-9]*\)".*/\1/p' gradle/libs.versions.toml)
CURRENT_JVM=$("$JAVA" -version 2>&1 | sed -n 's/.* version "\([0-9]*\).*/\1/p' | head -1)
if [ "$CURRENT_JVM" = "$REQUIRED_JVM" ]; then
  ok "JDK $CURRENT_JVM"
else
  fail "JDK $REQUIRED_JVM required, found: ${CURRENT_JVM:-none}"
fi
if [ -d "${ANDROID_HOME:-/nonexistent}" ]; then ok "Android SDK"; else fail "ANDROID_HOME not found"; fi

if [ "${1:-}" = "--full" ] && [ $FAILED -eq 0 ]; then
  # The committed wrapper jar has no Main-Class, so "java -jar" (gradlew) fails with it.
  if "$JAVA" -cp gradle/wrapper/gradle-wrapper.jar org.gradle.wrapper.GradleWrapperMain \
    detekt test :app:assembleDebug --continue --console=plain; then
    ok "detekt, unit tests and debug build"
  else
    fail "Gradle checks failed"
  fi
  if ! git ls-files -co --exclude-standard | grep -q '/src/test/'; then
    warn "there are no unit tests yet"
  fi
fi

if [ $FAILED -eq 0 ]; then ok "ready"; else fail "not ready"; fi
exit $FAILED
