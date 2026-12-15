import { AltClient } from "../src/index.js";

const client = new AltClient({ apiKey: "test-key" });
void client.asset({"asset_id": "sample"});
void client.request("alt-asset", {"asset_id": "sample"});
const streamResponse: Promise<Response> = client.request("alt-asset", {"asset_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("alt-asset", {"asset_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.asset({"asset_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("alt-asset", {"asset_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("alt-asset", {"asset_id": "sample"}, { responseType: "text" });
void rawText;


void client.auctions();
void client.request("alt-auctions");
// @ts-expect-error The selected operation requires its documented params.
void client.asset();
