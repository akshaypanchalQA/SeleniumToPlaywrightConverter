# SOP: Java to Playwright Conversion Logic

## Goal
Convert Selenium Java (TestNG) code into Playwright TypeScript.

## Strategy
We will use a multi-pass Regex replacement strategy.

### Pass 1: Structural Transformation
1.  **Remove Package/Imports**: Strip `package x;` and Java imports. Add Playwright imports: `import { test, expect } from '@playwright/test';`.
2.  **Class -> Describe**: Convert `public class Foo { ... }` to `test.describe('Foo', () => { ... });`.
3.  **Methods -> Tests/Hooks**:
    *   `@Test public void myTest() { ... }` -> `test('myTest', async ({ page }) => { ... });`
    *   `@BeforeMethod` -> `test.beforeEach(async ({ page }) => { ... });`
    *   `@AfterMethod` -> `test.afterEach(async ({ page }) => { ... });`

### Pass 2: Variable & Type Cleanup
1.  **Variable Declaration**: `String x = "y";` -> `const x = "y";` (or `let`).
    *   Regex: `\b(String|int|boolean|WebDriver|WebElement)\s+` -> `let ` (simplified).
2.  **Comments**: Preserve `//` and `/* */`.

### Pass 3: Selenium API Mapping
1.  **Driver -> Page**:
    *   `driver.get(url)` -> `await page.goto(url)`
    *   `driver.getTitle()` -> `await page.title()`
2.  **Locators**:
    *   `By.id("x")` -> `'#x'`
    *   `By.cssSelector("x")` -> `'x'`
    *   `By.xpath("x")` -> `'xpath=x'`
    *   `driver.findElement(By.id("x"))` -> `page.locator('#x')`
3.  **Actions**:
    *   `.click()` -> `.click()` (await prepended later)
    *   `.sendKeys("x")` -> `.fill("x")`
    *   `.getText()` -> `.textContent()`

### Pass 4: Async/Await Injection
*   Most Playwright calls are async.
*   We need to prepend `await` to: `page.goto`, `locator.click`, `locator.fill`, `expect...`.
*   Strategy: Identify Playwright calls and regex replace `(page|locator)\.` with `await $1.`.

### Pass 5: Assertions (TestNG -> Playwright)
1.  `Assert.assertEquals(actual, expected)` -> `expect(actual).toBe(expected)`
2.  `Assert.assertTrue(condition)` -> `expect(condition).toBeTruthy()`

## Edge Cases
*   **Complex Logic**: Loops and Ifs should remain mostly valid JS if syntax is similar, but Java specific lib calls (e.g. `System.out.println`) need mapping (`console.log`).
*   **Page Object Models**: If the user pastes a raw test file, we assume standard script structure. POM conversion is out of scope for V1.
