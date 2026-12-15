import { AltClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new AltClient({ apiKey });

  const search = await client.search({ q: "Jordan", per_page: 3 });
  console.log("search", search);
  const soldListings = await client.soldListings({ q: "Jordan", per_page: 3 });
  console.log("soldListings", soldListings);
