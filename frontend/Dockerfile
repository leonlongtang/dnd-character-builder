# D&D Character Builder — React/Vite frontend
# Multi-stage: build with Node, serve with nginx

FROM node:20-alpine AS builder

WORKDIR /app

# Install deps (include devDependencies for build)
COPY package.json package-lock.json ./
RUN npm ci

COPY . .
# Optional: pass backend URL at build time, e.g. --build-arg VITE_API_URL=http://localhost:8000
ARG VITE_API_URL=
ENV VITE_API_URL=$VITE_API_URL
RUN npm run build

# Production: nginx serves static files
FROM nginx:alpine

# SPA routing and static assets
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
