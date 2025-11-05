import { encode } from "@toon-format/toon";

let input = "";
process.stdin.on("data", chunk => input += chunk);
process.stdin.on("end", () => {
  try {
    const jsonData = JSON.parse(input);
    const toon = encode(jsonData);
    console.log(toon); // 👈 Sent back to Python stdout
  } catch (err) {
    console.error("Error:", err.message);
    process.exit(1);
  }
});
