# Project Constitution (gemini.md)

## 1. Project Overview
**Goal:** Develop a web-based Selenium Java (TestNG) to Playwright (TypeScript/JavaScript) converter.
**North Star:** A Web UI where users input Java code and see/save the converted Playwright code.

## 2. Data Schemas

### Core Logic (Conversion)
**Input (`ConversionRequest`):**
```json
{
  "source_code": "string (Java code content)",
  "output_language": "typescript" // or "javascript"
}
```

**Output (`ConversionResponse`):**
```json
{
  "converted_code": "string (Playwright code)",
  "status": "success | error",
  "logs": [
    "string (trace of what was converted or skipped)"
  ]
}
```

## 3. Behavioral Rules
1.  **Completeness:** Convert everything from the source.
2.  **Readability First:** Prioritize readable, idiomatic Playwright code over strict 1:1 API mapping for strictness sake.
3.  **Framework Mapping:** 
    - `Map TestNG @Test` -> `test('name', async ({ page }) => { ... })`
    - Map `TestNG @BeforeMethod` -> `test.beforeEach(...)`
    - Map `Selenium By.id(...)` -> `page.locator('#...')`
    - Map `Selenium By.xpath(...)` -> `page.locator('xpath=...')` (or better, css if possible, but keep simple first)

## 4. Architectural Invariants
- Use B.L.A.S.T. methodology.
- 3-Layer Architecture: Architecture (SOPs), Navigation (LLM), Tools (Python scripts).
- `gemini.md` is law.
- `tools/` must be deterministic Python scripts.
- Intermediate files in `.tmp/`.

## 5. Maintenance Log
*No entries yet.*
