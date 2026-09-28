# Auto Triangulate

Triangulates a face as a fan from a vertex you choose, so you control the edge flow. Keeps the face's material and smooth/flat shading.

## Installation

1. In Blender, open `Edit → Preferences → Add-ons`.
2. Click the dropdown arrow in the top-right corner and choose **Install from Disk...**
3. Select `fan_triangulate.py` and enable the add-on.

Requires Blender 5.0 or newer.

## Usage

1. Enter Edit Mode.
2. Select a face, then select one of its vertices.
3. Choose `Mesh → Fan Triangulate`.


# UV Line Detector

Finds and selects UV edge segments that are almost parallel to the U or V axis but not exactly, so you can spot slightly crooked lines in a UV layout.

## Installation

1. In Blender, open `Edit → Preferences → Add-ons`.
2. Install the file:
   - **Blender 4.2+:** click the dropdown arrow in the top-right corner and choose **Install from Disk...**
   - **Older versions:** click **Install...**
3. Select `uv_line_detector.py` and enable the add-on.

Requires Blender 2.80 or newer.

## Usage

1. In the UV Editor, press `N` to open the sidebar.
2. Open the **UV Line Detector** tab and set the tolerances.
3. Click **Detect Nearly-Aligned Points**.
