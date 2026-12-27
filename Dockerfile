# Multi-Stage Docker File for server go binary
FROM golang:1.27.3-alpine AS base
WORKDIR /src

COPY go.mod go.sum .
RUN go mod download
COPY . .

FROM base AS build-server
RUN go build -o /bin/server ./cmd/server


FROM scratch AS prod
COPY --from=build-server /bin/server /bin/
# starts server
ENTRYPOINT [ "/bin/server" ]