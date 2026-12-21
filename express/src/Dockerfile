FROM node:20-alpine

WORKDIR /app

COPY express/package.json express/package-lock.json ./

RUN npm ci

COPY express/src/ ./src/

EXPOSE 3000

CMD ["node", "src/main.js"]
