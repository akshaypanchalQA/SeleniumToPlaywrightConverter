import re

def convert(java_code: str) -> str:
    lines = java_code.split('\n')
    converted_lines = []
    
    # Simple state machine or just robust regex replacement?
    # Let's use robust regex on the whole string for structure, then line by line for details.
    
    ts_code = java_code
    
    # ---------------------------------------------------------
    # Pass 1: Structural Transformation
    # ---------------------------------------------------------
    
    # Imports - Just wipe them and add Playwright imports
    ts_code = re.sub(r'package\s+[\w\.]+;', '', ts_code)
    ts_code = re.sub(r'import\s+[\w\.]+;', '', ts_code)
    
    # Class -> Describe
    # Matches: public class ClassName {
    ts_code = re.sub(r'public\s+class\s+(\w+)\s*\{', r"test.describe('\1', () => {", ts_code)
    
    # Methods -> Tests
    # @Test public void testName() {
    ts_code = re.sub(r'@Test\s*public\s+void\s+(\w+)\(\)\s*\{', r"test('\1', async ({ page }) => {", ts_code)
    
    # BeforeMethod -> beforeEach
    ts_code = re.sub(r'@BeforeMethod\s*public\s+void\s+(\w+)\(\)\s*\{', r"test.beforeEach(async ({ page }) => {", ts_code)
    
    # AfterMethod -> afterEach
    ts_code = re.sub(r'@AfterMethod\s*public\s+void\s+(\w+)\(\)\s*\{', r"test.afterEach(async ({ page }) => {", ts_code)

    # ---------------------------------------------------------
    # Pass 2: Selenium API Mapping
    # ---------------------------------------------------------
    
    # Specific Locator Strategies
    # driver.findElement(By.id("foo"))
    # We first convert By.id("foo") to string '#foo'
    ts_code = re.sub(r'By\.id\("([^"]+)"\)', r"'#\1'", ts_code)
    ts_code = re.sub(r'By\.cssSelector\("([^"]+)"\)', r"'\1'", ts_code)
    ts_code = re.sub(r'By\.xpath\("([^"]+)"\)', r"'xpath=\1'", ts_code)
    
    # Now convert driver.findElement(locator) -> page.locator(locator)
    ts_code = re.sub(r'driver\.findElement\(([^)]+)\)', r"page.locator(\1)", ts_code)
    
    # driver.get -> page.goto
    ts_code = re.sub(r'driver\.get\(([^)]+)\);', r"await page.goto(\1);", ts_code)
    
    # Actions
    # .click() -> await .click()
    # Problem: how to find the start of the line? 
    # Let's do a generic replacement for actions on locators.
    # We'll assume the syntax is `something.click()`
    # We will defer 'await' insertion to a general pass.
    
    # sendKeys -> fill
    ts_code = re.sub(r'\.sendKeys\(([^)]+)\)', r".fill(\1)", ts_code)
    
    # getText -> textContent (Wait, getText() in Selenium is innerText, textContent is slightly different but usually what we want)
    ts_code = re.sub(r'\.getText\(\)', r".textContent()", ts_code)

    # ---------------------------------------------------------
    # Pass 3: Assertions
    # ---------------------------------------------------------
    
    # Assert.assertEquals(actual, expected)
    # Note: Regex needs to be careful about nested parens. Basic heuristic for now.
    ts_code = re.sub(r'Assert\.assertEquals\((.+?),\s*(.+?)\);', r"expect(\1).toBe(\2);", ts_code)
    ts_code = re.sub(r'Assert\.assertTrue\((.+?)\);', r"expect(\1).toBeTruthy();", ts_code)

    # ---------------------------------------------------------
    # Pass 4: Variable & Logic Cleanup
    # ---------------------------------------------------------
    
    # System.out.println -> console.log
    ts_code = re.sub(r'System\.out\.println\((.*)\);', r"console.log(\1);", ts_code)
    
    # Type declarations: String foo = ... -> const foo = ...
    # This is hard. Let's do a blanket replace for common types at start of lines
    ts_code = re.sub(r'\b(String|int|boolean|long|double)\s+', 'let ', ts_code)
    ts_code = re.sub(r'\bWebElement\s+', 'const ', ts_code) # WebElements are usually locators
    
    # ---------------------------------------------------------
    # Pass 5: Async Await Injection
    # ---------------------------------------------------------
    # Heuristic: If line contains `page.` or `.click()` or `.fill()` or `expect(`, prepend await if not present.
    # Note: `expect` usually doesn't need await unless assertions are async (like .toBeVisible()).
    # `expect(x).toBe(y)` matches instant values. `expect(locator).toBeVisible()` is async.
    # For now, let's just await page interactions.
    
    def add_await(match):
        content = match.group(0)
        if content.strip().startswith('await '):
            return content
        if 'page.goto' in content: return 'await ' + content
        if '.click' in content: return 'await ' + content + ';' if ';' not in content else 'await ' + content
        if '.fill' in content: return 'await ' + content + ';' if ';' not in content else 'await ' + content
        return content

    # This is tricky with regex. Let's process line by line for this.
    final_lines = []
    
    # Prepend imports
    final_lines.append("import { test, expect } from '@playwright/test';")
    final_lines.append("")

    for line in ts_code.split('\n'):
        stripped = line.strip()
        new_line = line
        
        # Add await to locators actions
        if ('page.locator' in stripped or 'driver.findElement' in stripped) and ('.click' in stripped or '.fill' in stripped or '.textContent' in stripped):
            if not stripped.startswith('await'):
                new_line = new_line.replace(stripped, 'await ' + stripped)
        
        # Fix the 'const x = await ...' case
        # If we have `const el = page.locator(...)`, locator isn't async.
        # If we have `await el.click()`, that is async.
        
        # Fix generic types left over
        new_line = new_line.replace('WebDriver driver;', '// const { page } = ... (injected by test)');
        
        final_lines.append(new_line)
        
    result = '\n'.join(final_lines)
    
    # Final cleanup of empty lines sequences
    result = re.sub(r'\n{3,}', '\n\n', result)
    
    return result

if __name__ == "__main__":
    # Test stub
    sample = """
    package com.example;
    import org.testng.Assert;
    import org.testng.annotations.Test;
    
    public class LoginTest {
        @Test
        public void testLogin() {
            driver.get("https://example.com");
            driver.findElement(By.id("username")).sendKeys("user");
            driver.findElement(By.id("submit")).click();
            String title = driver.getTitle();
            Assert.assertEquals(title, "Dashboard");
        }
    }
    """
    print(convert(sample))
