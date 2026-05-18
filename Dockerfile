FROM ghost:6-alpine

USER root

COPY config.production.json /var/lib/ghost/config.production.json

COPY website/content/themes/mammalian /home/node/mammalian-theme
RUN chown -R node:node /home/node/mammalian-theme

RUN printf '#!/bin/sh\nset -e\nmkdir -p /var/lib/ghost/content/themes\nchown -R node:node /var/lib/ghost/content\nrm -rf /var/lib/ghost/content/themes/mammalian\ncp -r /home/node/mammalian-theme /var/lib/ghost/content/themes/mammalian\nexec docker-entrypoint.sh "$@"\n' \
    > /usr/local/bin/theme-entrypoint.sh \
    && chmod +x /usr/local/bin/theme-entrypoint.sh

ENTRYPOINT ["/usr/local/bin/theme-entrypoint.sh"]
CMD ["node", "current/index.js"]
