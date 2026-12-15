# Green-screen filming card

- Group takes by setup. Record camera and tripod marks, floor marks and presenter distance.
- Lock exposure and white balance. Record light positions and settings. Note shadows, wardrobe and props.
- Capture a few seconds of empty screen. Record moving hands, spread fingers, fast gestures, hair edges, glasses, watch and reflective props.
- Start a fresh setup record after any change. Check difficult frames for each new recording.

At ingest use the private shoot folder’s .technical-shoot.json keyed by exact clip name with source_sha from the card hash, client, project, presenter, camera, distance, exposure, white_balance, lighting, positions, wardrobe, props and shadows. Add empty_plate when available. Record calibration and verified_against by digest, edge_pass, motion_pass, prop_pass and shadow_pass only after measuring that clip. Offload updates .technical-groups.json on the editing SSD. Missing plate or setup uses normal source-specific calibration. Existing footage needs no reshoot.
