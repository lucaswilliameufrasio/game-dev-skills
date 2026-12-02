# Bevy

Identify workspace package, Cargo.lock, resolved features and Rust toolchain (`rustc -Vv`; `cargo tree --locked --offline` where dependencies are cached). Read docs for the resolved Bevy release; schedule, message/event and render APIs can differ. Specify fixed schedules and ordering only where data dependencies require it. Keep headless App tests for rules and actual native/WASM window runs for visuals and asset paths. Use tracing and graphics tools when available; if GPU initialization or WASM is unsupported on a tier, record the gap rather than migrate engines.
