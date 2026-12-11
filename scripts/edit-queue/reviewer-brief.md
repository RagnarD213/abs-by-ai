# Queue review

The queue sends a local job descriptor to xreview/queue_review.py. Each reviewer gets the shared xreview/BRIEF.md and schema.json with the isolated inputs. The editor keeps the existing gates and self bake-off. The adapter returns a single verdict and parks incomplete reviews or findings for the editor. Never send DELIVERY.json, WORK_PACKET.json, previous findings or build logs to a reviewer.
