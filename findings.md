# Findings

## Research & Discoveries

### Selenium to Playwright Mapping
*   **Fundamental Difference**: Selenium is synchronous/blocking (mostly), Playwright is async/await.
*   **Locators**:
    *   `By.id("foo")` -> `page.locator('#foo')`
    *   `By.cssSelector(".bar")` -> `page.locator('.bar')`
    *   `By.xpath("//div")` -> `page.locator('xpath=//div')`
*   **Actions**:
    *   `element.click()` -> `await locator.click()`
    *   `element.sendKeys("text")` -> `await locator.fill("text")`
*   **Assertions**:
    *   `Assert.assertEquals(a, b)` -> `expect(a).toBe(b)`
    *   `assertTrue(element.isDisplayed())` -> `await expect(locator).toBeVisible()`

### Architecture Constraints
*   **B.L.A.S.T.** requires Python tools for logic.
*   **Web UI** is required.
*   **Integration**: We need a server (likely FastAPI) to bridge the Python Tools (converter logic) with the Frontend UI.

## Constraints
*   **Input**: Java String (TestNG based).
*   **Output**: Playwright TypeScript String.
*   **Tech Stack**: 
    *   Logic: Python (Regex/AST).
    *   UI: Vite + React (suggested).
    *   Bridge: FastAPI/Flask (needed to serve the UI and run tools).
