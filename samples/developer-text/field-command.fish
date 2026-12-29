# Fictional Fish function for source display; do not run as a test.
function describe_field --description 'Format a fictional reading'
    set -l label $argv[1]
    set -l value $argv[2]
    printf '%s: %s\n' "$label" "$value"
end
