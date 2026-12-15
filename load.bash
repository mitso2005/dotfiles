# Source this file from an interactive Bash shell.
[[ $- == *i* ]] || return 0

__dotfiles_dir=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || return

case ":$PATH:" in
    *":$HOME/.local/bin:"*) ;;
    *) export PATH="$PATH:$HOME/.local/bin" ;;
esac

alias ..='cd ..'
alias ...='cd ../..'
alias cdp='p'

cdd() {
    cd -- "$__dotfiles_dir"
}

p() {
    if (( $# > 1 )); then
        printf 'Usage: p [project]\n' >&2
        return 2
    fi

    local root=${DOTFILES_PROJECTS_DIR:-$HOME/projects}
    local shortcuts="$HOME/.config/dotfiles/projects.conf"
    local name=${1-} destination key path
    if [[ -z $name ]]; then
        cd -- "$root"
        return
    fi

    destination=$name
    if [[ -r $shortcuts ]]; then
        while read -r key path || [[ -n $key ]]; do
            if [[ $key == "$name" && $key != \#* && -n $path ]]; then
                destination=$path
                break
            fi
        done < "$shortcuts"
    fi

    case $destination in
        /*) cd -- "$destination" ;;
        '~/'*) cd -- "$HOME/${destination:2}" ;;
        *) cd -- "$root/$destination" ;;
    esac
}

alias g='git'
alias gs='git status --short --branch'
alias ga='git add'
alias gc='git commit'
alias gd='git diff'
alias gds='git diff --staged'
alias gl='git log --oneline --graph --decorate -12'
alias gb='git branch'
alias gsw='git switch'
alias gnb='git switch -c'
alias gf='git fetch'
alias gp='git pull --ff-only'
alias gpl='git pull --ff-only'
alias gpush='git -c push.default=simple -c push.autoSetupRemote=true push'

if command -v starship >/dev/null; then
    export STARSHIP_CONFIG="$__dotfiles_dir/starship.toml"
    if ! declare -F starship_precmd >/dev/null; then
        eval "$(starship init bash)"
    fi
fi

dotreload() {
    source "$__dotfiles_dir/load.bash"
}

banner() {
    __dotfiles_finish_animation
    [[ -z ${__dotfiles_animation_pid-} ]] || return 0
    __dotfiles_start_animation
}

__dotfiles_stop_animation() {
    kill -TERM "$__dotfiles_animation_pid" 2>/dev/null || return 0
    # Wait for the renderer to restore the terminal before the command writes.
    read -r -t 1 -u "$__dotfiles_animation_fd" _ || true
}

__dotfiles_finish_animation() {
    if [[ -n ${__dotfiles_animation_pid-} ]] && ! kill -0 "$__dotfiles_animation_pid" 2>/dev/null; then
        exec {__dotfiles_animation_fd}<&-
        PS0=$__dotfiles_previous_ps0
        unset __dotfiles_animation_pid __dotfiles_animation_fd __dotfiles_previous_ps0
    fi
}

__dotfiles_start_animation() {
    [[ -t 0 && -t 1 && ${TERM:-dumb} != dumb && ${DOTFILES_NO_ANIMATION:-0} != 1 ]] || return 1
    local runtime ready parent=$BASHPID
    runtime=$(type -P bun || type -P node) || return 1
    exec {__dotfiles_animation_fd}< <(exec "$runtime" "$__dotfiles_dir/banner-player.mjs" \
        "$parent" "${DOTFILES_PROJECTS_DIR:-$HOME/projects}" 2>/dev/null)
    __dotfiles_animation_pid=$!
    if ! read -r -t 1 -u "$__dotfiles_animation_fd" ready || [[ $ready != ready ]]; then
        kill -TERM "$__dotfiles_animation_pid" 2>/dev/null || true
        exec {__dotfiles_animation_fd}<&-
        unset __dotfiles_animation_pid __dotfiles_animation_fd
        return 1
    fi

    __dotfiles_previous_ps0=${PS0-}
    PS0='$(__dotfiles_stop_animation)'$__dotfiles_previous_ps0
    if [[ -z ${__dotfiles_animation_hook_installed:-} ]]; then
        if [[ $(declare -p PROMPT_COMMAND 2>/dev/null) != 'declare -a '* ]]; then
            PROMPT_COMMAND=("${PROMPT_COMMAND-}")
        fi
        PROMPT_COMMAND+=(__dotfiles_finish_animation)
        __dotfiles_animation_hook_installed=1
    fi
}

if [[ -t 1 && -z ${SSH_CONNECTION:-} && -z ${__dotfiles_banner_shown:-} ]]; then
    __dotfiles_banner_shown=1
    __dotfiles_start_animation || true
fi
