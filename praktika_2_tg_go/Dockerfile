# Dockerfile for Telegram conversation bot in Go

# Use the official Golang image to create a binary.
FROM golang:1.20 AS builder

# Set the Current Working Directory inside the container
WORKDIR /app

# Copy go mod and sum files
COPY go.mod go.sum ./

# Download all dependencies. Dependencies will be cached if the go.mod and go.sum files are not changed
RUN go mod download

# Copy the source from the current directory to the Working Directory inside the container
COPY . .

# Build the Go app with static linking
RUN go build -ldflags="-w -s" -o persistent_conversation_bot .

# Use a minimal image for the final artifact
FROM alpine:latest
RUN apk --no-cache add ca-certificates libc6-compat

WORKDIR /root/

# Copy the Pre-built binary file from the previous stage
COPY --from=builder /app/persistent_conversation_bot .
COPY .env .

# Ensure the binary has execution permissions
RUN chmod +x persistent_conversation_bot

# Command to run the executable
CMD ["./persistent_conversation_bot"]