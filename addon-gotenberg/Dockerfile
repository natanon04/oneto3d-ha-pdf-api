FROM gotenberg/gotenberg:8
USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends jq \
  && rm -rf /var/lib/apt/lists/*
COPY run.sh /usr/local/bin/oneto3d-gotenberg-run
RUN chmod +x /usr/local/bin/oneto3d-gotenberg-run
USER gotenberg
ENTRYPOINT ["/usr/local/bin/oneto3d-gotenberg-run"]
