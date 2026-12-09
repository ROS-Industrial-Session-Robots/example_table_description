#!/usr/bin/env bash
# Check the installed ROS 2 package: the launch file loads, the table expands,
# check_urdf accepts it and every mesh resolves.
# Run in a sourced workspace after `colcon build`.
set -euo pipefail
PACKAGE=example_table_description
SHARE=$(ros2 pkg prefix --share "$PACKAGE")
URDF=$(mktemp --suffix=.urdf)

ros2 launch "$PACKAGE" view_table_example.launch.py --show-args

xacro "$SHARE/urdf/table_example.urdf.xacro" > "$URDF"
check_urdf "$URDF"

missing=0
for uri in $(grep -o '\(package\|file\)://[^"]*' "$URDF" | sort -u); do
  path=${uri#file://}
  [[ $uri == package://* ]] && path="$SHARE/${uri#package://$PACKAGE/}"
  [ -f "$path" ] || { echo "Missing mesh: $uri"; missing=1; }
done
exit $missing
