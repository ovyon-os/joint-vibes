FROM rust:1.82-slim-bookworm AS builder

WORKDIR /app
COPY Cargo.toml .
COPY src ./src
RUN cargo build --release

FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*
COPY --from=builder /app/target/release/ovyon-bridge /usr/local/bin/ovyon-bridge

ENV OVYON_ENV=production
ENV OVYON_CONFIG=/etc/ovyon/config.toml

ENTRYPOINT ["/usr/local/bin/ovyon-bridge"]
CMD ["--env", "production"]
