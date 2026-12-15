import { XboxClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new XboxClient({ apiKey });

  const search = await client.search({ query: "Forza" });
  console.log("search", search);
  const collection = await client.collection({ id: "TopFreeGames" });
  console.log("collection", collection);
