# Interview notes

**What did feedback buy?** Feedback alone improved decision coverage from 94.44% to 95.56% at fixed count but lost one detection per 50 trials. A path can be familiar even when a new input on it exposes a fault.

**How did you avoid learning the bug?** Generate against a control with no access to the changed source or oracle. Freeze the suite, then score it with an independent specification. Recreate the changed function for replay. Author-visible programs still limit external validity.

**Would you discard redundant tests?** Prioritize them first. Equivalent coverage kept only 190 of 6,400 rows and lost 18 detections. Preserve known regression witnesses as a separate requirement before reducing.

**Why no Rust or SMT dependency?** The measured mutation bottleneck was unnecessary copying. Removing it retained the output digest. Restricted predicate enumeration fits this corpus and makes unhandled conditions explicit.
