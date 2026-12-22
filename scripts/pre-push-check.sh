#!/usr/bin/env bash
#
# Run `mise run check` against a clean checkout of each commit being pushed,
# so uncommitted and untracked files are excluded.
#
# Usage:
#   As a pre-push hook: ref lines are read from stdin, as provided by git.
#   Manually:           scripts/pre-push-check.sh (checks HEAD)
#
# Dependencies: git, mise

set -euo pipefail

# Global so the EXIT trap can see it
worktree_dir=''

######################################
# Print an error message to stderr.
# Arguments:
#   Message to print.
# Outputs:
#   Writes the message to stderr.
######################################
err() {
    echo "pre-push-check: $*" >&2
}

######################################
# Remove the temporary worktree, if one exists.
# Globals:
#   worktree_dir
######################################
cleanup() {
    [[ -n "${worktree_dir}" ]] || return 0
    git worktree remove --force "${worktree_dir}" &> /dev/null ||
        rm -rf -- "${worktree_dir}"
    git worktree prune
    worktree_dir=''
}

######################################
# Collect the unique commits being pushed.
# Arguments:
#   None. Reads git pre-push ref lines from stdin, unless stdin is a terminal.
# Outputs:
#   Writes one commit SHA per line to stdout.
# Returns:
#   Non-zero if HEAD cannot be resolved during a manual run.
######################################
pushed_commits() {
    if [[ -t 0 ]]; then
        git rev-parse --verify 'HEAD^{commit}'
        return
    fi

    local local_ref local_sha remote_ref remote_sha commit
    local -A seen=()

    while read -r local_ref local_sha remote_ref remote_sha; do
        # An all-zero SHA means the remote ref is being deleted.
        [[ "${local_sha}" =~ ^0+$ ]] && continue
        # Peel annotated tags; skip refs that do not point to a commit.
        commit="$(git rev-parse --verify --quiet "${local_sha}^{commit}")" ||
            continue
        [[ -n "${seen[${commit}]:-}" ]] && continue
        seen["${commit}"]=1
        echo "${commit}"
    done
}

######################################
# Check one commit in a temporary detached worktree.
# Globals:
#   worktree_dir
# Arguments:
#   Commit SHA.
# Returns:
#   Exits non-zero if setup or any check fails.
######################################
check_commit() {
    local commit="$1"

    worktree_dir="$(mktemp -d "${TMPDIR:-/tmp}/pre-push.XXXXXX")"
    git worktree add --quiet --detach "${worktree_dir}" "${commit}"

    echo "==> Checking ${commit:0:12}"
    (
        cd "${worktree_dir}"
        export MISE_TRUSTED_CONFIG_PATHS="${worktree_dir}"
        # The postinstall hook runs `git checkout main`, which fails in a worktree.
        export MISE_NO_HOOKS=1
        mise exec -- uv sync --locked --quiet
        mise run --force check
    ) < /dev/null

    cleanup
}

main() {
    local repo_root commits commit
    repo_root="$(git rev-parse --show-toplevel)"
    cd "${repo_root}"

    commit_list="$(pushed_commits)"
    if [[ -z "${commit_list}" ]]; then
        return 0
    fi
    mapfile -f commits <<< "${commit_list}"

    # Git hooks export variables that would point back at the main checkout.
    # shellcheck disable=SC2046
    unset $(git rev-parse --local-env-vars) VIRTUAL_ENV

    trap cleanup EXIT
    trap 'err "failed while checking ${commit:0:12}"' ERR
    trap 'exit 130' INT
    trap 'exit 143' TERM

    for commit in "${commits[@]}"; do
        check_commit "${commit}"
    done
}

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    main "$@"
fi
