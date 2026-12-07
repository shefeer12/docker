# Stage 1: Build
FROM node:20-alpine AS build

WORKDIR /src

COPY package.json ./

RUN npm install

COPY server.js ./

RUN npm run build


# Stage 2: Production
FROM node:20-alpine

ENV NODE_ENV=production

WORKDIR /app

COPY --from=build /src/dist ./dist

EXPOSE 3000

CMD ["node", "dist/server.js"]
