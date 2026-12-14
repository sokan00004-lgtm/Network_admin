FROM node:20-alphine

COPY express/ express/

WORKDIR /express

RUN npm install express

EXPOSE 3000

CMD ["node", "src/main.js"]

