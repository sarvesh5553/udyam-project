import fs from "fs";
import path from "path";
import FormRenderer from "./components/FormRenderer";

export default function Page() {
  // Load fields.json from scraper
  const filePath = path.join(process.cwd(), "../scraper/fields.json");
  const fields = JSON.parse(fs.readFileSync(filePath, "utf-8"));

  return (
    <main className="p-6">
      <h1 className="text-2xl font-bold mb-6">Udyam Registration Form</h1>
      <FormRenderer fields={fields} />
    </main>
  );
}
