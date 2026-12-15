import { XboxClient } from "../src/index.js";

const client = new XboxClient({ apiKey: "test-key" });
void client.collection({"id": "TopFreeGames"});
void client.request("xbox-collection", {"id": "TopFreeGames"});
const streamResponse: Promise<Response> = client.request("xbox-collection", {"id": "TopFreeGames"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("xbox-collection", {"id": "TopFreeGames"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collection({"id": "TopFreeGames"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("xbox-collection", {"id": "TopFreeGames", "cursor": "sample", "locale": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("xbox-collection", {"id": "TopFreeGames"}, { responseType: "text" });
void rawText;


void client.browse();
void client.request("xbox-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.collection();
