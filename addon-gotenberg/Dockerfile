FROM gotenberg/gotenberg:8
USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends jq gosu \
  && rm -rf /var/lib/apt/lists/*
COPY run.sh /usr/local/bin/oneto3d-gotenberg-run
RUN chmod +x /usr/local/bin/oneto3d-gotenberg-run
ENTRYPOINT ["/usr/local/bin/oneto3d-gotenberg-run"]
