FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive QT_QPA_PLATFORM=offscreen
RUN apt-get update \
    && apt-get install -y --no-install-recommends freecad-python3 python3 \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONPATH=/usr/lib/freecad-python3/lib
WORKDIR /work
ENTRYPOINT ["/usr/bin/python3", "build.py"]
