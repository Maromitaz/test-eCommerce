FROM postgres:18.3-alpine3.23

RUN addgroup -S postgresgroup && \
    adduser -S postgresusr -G postgresgroup && \
    echo "postgresusr:postgespsswd" | chpasswd
