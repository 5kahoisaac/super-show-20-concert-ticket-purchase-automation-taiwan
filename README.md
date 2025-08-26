# SJ Show 20 (Taiwan) concert ticket purchase automation

This project automates the purchase of 2 concert tickets on [https://tixcraft.com/activity/detail/25_sjtp](https://tixcraft.com/activity/detail/25_sjtp) using the `browser_use` library and the `deepseek/deepseek-chat-v3-0324:free` model from OpenRouter. It includes a test mode for development on [https://ticket-training-2.onrender.com/](https://ticket-training-2.onrender.com/). The task instructions are defined in `concert.prompt.md`, and the script supports dynamic configuration via environment variables.

## Features
- Automates navigation, queuing, time slot selection, membership entry, seat selection, and ticket purchase.
- Supports test mode for safe development on a training website.
- Uses environment variables for configuration (e.g., `TEST_MODE`, `MEMBER_ID`, `OPENROUTER_API_KEY`).
- Logs all actions and errors to `ticket_purchase.log` for debugging.
- Compatible with OpenRouter’s free model for cost-effective testing.

## Prerequisites
- **Python**: Version 3.8 or higher.
- **Dependencies**:
  - `browser_use`: AI-driven browser automation library (ensure you have the correct version).
  - `python-dotenv`: For loading environment variables.
  - `openai`: For OpenRouter API integration.
- **OpenRouter Account**: Obtain an API key from [https://openrouter.ai/keys](https://openrouter.ai/keys).
- **Prompt File**: A `concert.prompt.md` file with task instructions (see [Prompt Setup](#prompt-setup)).
- **uv**: A fast and efficient Python package manager (recommended over `pip`).

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```
2. Install `uv` (a faster alternative to `pip` with better dependency resolution):
   ```bash
   # For Mac/Linux:
    source .venv/bin/activate

    # For Windows:
    .venv\Scripts\activate
   ```
3. Install dependencies using `uv`:
   ```bash
   uv pip install browser-use
   uvx playwright install chromium --with-deps
   ```
   **Why uv?** `uv` is significantly faster than `pip`, offers better dependency resolution, and simplifies virtual environment management. It ensures a more reliable setup for this project.
4. Create a `.env` file in the project root with the following:
   ```plaintext
   TEST_MODE=true  # Set to False for production mode

   OPENROUTER_API_KEY=your_openrouter_api_key_here
   MODEL=deepseek/deepseek-chat-v3-0324:free

   MEMBER_ID=SE123456789  # Your membership ID
   ```
5. Ensure `concert.prompt.md` exists in the project root with the task instructions (see [Prompt Setup](#prompt-setup)).

## Prompt Setup
The `concert.prompt.md` file defines the automation steps. A sample structure is:

```markdown
# Concert Ticket Purchase Automation Task

{{TEST_MODE_MESSAGE}}

Task: Automate purchasing 2 concert tickets on https://tixcraft.com/activity/detail/25_sjtp using a browser automation agent, with a test mode option. Follow these steps:

0. **Test Mode Check**:
   - If `test_mode` is enabled, use the test mode instructions for Step 1. Otherwise, use the original Step 1.

1. **Navigate to the Website**:
   - **Original (Non-Test Mode)**:
     - Visit https://tixcraft.com/activity/detail/25_sjtp.
     - If the page fails to load (e.g., "This site can’t be reached" or "ERR_TIMED_OUT"), refresh every 5 seconds, up to 10 retries. Log each retry with timestamp.
   - **Test Mode**:
     - Visit https://ticket-training-2.onrender.com/.
     - If present, check the checkbox with text like "我已閱讀並了解" and click the "確認" (Submit) button nearby.
     - Input "10" into the input field with placeholder "請輸入倒數秒數" (Enter Countdown Seconds).
     - Click the "開始倒數計時" (Start Countdown) button.

2. **Handle Queuing**:
   - If the page shows queuing content (e.g., countdown timer, queue status), monitor until resolved.
   - Wait for the main ticketing page to load, identified by a button with text like "立即購票" (Buy Now).

3. **Initiate Ticket Purchase**:
   - Locate and click the "立即購票" (Buy Now) button. If not visible, wait up to 30 seconds, checking every 5 seconds.
   - If the button doesn’t appear after 30 seconds, refresh the page and retry up to 3 times. Log failures.

4. **Select Time Slots**:
   - Once a `<table>` element lists concert time slots, identify rows with a button containing text like "立即訂購" (Book Now).
   - Open each "立即訂購" button in a new browser tab. Track all opened tabs.

5. **Enter Membership Details**:
   - In each tab, wait for an input field with placeholder like "請輸入會員編號" (Enter Member ID).
   - Enter the member ID "{{MEMBER_ID}}".
   - If an alert confirms valid input, accept it. If no alert appears within 10 seconds, log an error and switch to the next tab.

6. **Select Seats**:
   - After page refresh, locate the "請選擇區域" (Select Area) section with seat options.
   - Identify buttons with format "<Area> <Price> <Status>", e.g., "A1區 6880 熱賣中", "A1區 6880 剩餘 XX", or "A1區 6880 已售完".
   - Skip seats with status "已售完" (Sold Out) or areas "特B" or "L5看台區".
   - Click the first available seat button (status "熱賣中" or "剩餘 XX"). If none available, close the tab and try the next.

7. **Complete Purchase**:
   - On the ticket selection page, select 2 tickets under "數量選擇" (Quantity Selection).
   - Check the terms and conditions checkbox with text like "我已詳細閱讀且同意會員服務條款...".
   - If a CAPTCHA image appears, use a third-party service (e.g., 2Captcha) or prompt for manual input. Log the attempt.
   - Click the "確認張數" (Confirm Quantity) button.
   - If an alert with text like "請先詳閱且同意會員服務條款後再行送出動作" appears, accept it and retry "確認張數".

8. **Error Handling**:
   - Log all errors (e.g., page load failures, missing elements, CAPTCHA issues) with timestamps and details.
   - On step failure after retries, switch to the next tab or time slot.
   - If all tabs fail, return a summary of errors and stop.

9. **Success Criteria**:
   - Success is confirmed if 2 tickets are purchased in at least one tab.
   - Return a message with the time slot, seat area, and price.

10. **Constraints**:
    - Only interact with specified elements.
    - Respect website terms of service and limit requests (e.g., 1 refresh per 5 seconds).
    - Pause and prompt the user if manual CAPTCHA input is needed.
```

Ensure the `{{TEST_MODE_MESSAGE}}` and `{{MEMBER_ID}}` placeholders are present for dynamic replacement.

## Usage
1. Ensure the `.env` file is configured and `concert.prompt.md` is in the project root.
2. Run the script:
   ```bash
   uv run main.py
   ```
3. Check the console for results and `ticket_purchase.log` for detailed logs.
   - In test mode (`TEST_MODE=True`), the script uses the training site.
   - In production mode (`TEST_MODE=False`), it targets the live site (use cautiously due to terms of service).

## Environment Variables
- `TEST_MODE`: Set to `True` for test mode or `False` for production mode.
- `OPENROUTER_API_KEY`: Your OpenRouter API key.
- `MODEL`: The AI model (default: `deepseek/deepseek-chat-v3-0324:free`).
- `MEMBER_ID`: Your membership ID for ticket purchase (e.g., `SE168353114`).

## Logging
- Logs are saved to `./ticket_purchase.log`.
- Includes timestamps, test mode status, task results, and errors.
- Check logs for debugging issues like file errors or API failures.

## Notes
- **Rate Limits**: The free model (`deepseek/deepseek-chat-v3-0324:free`) has a limit of 50 requests/day (1000/day with 10+ credits). Test sparingly to avoid hitting limits. Consider purchasing credits on OpenRouter for more reliable testing.
- **Legal/Ethical Considerations**: Automated ticket purchasing may violate [https://tixcraft.com](https://tixcraft.com)'s terms of service. Use production mode (`TEST_MODE=False`) cautiously and verify compliance. The test site (`https://ticket-training-2.onrender.com/`) is assumed safe for automation.
- **browser_use Compatibility**: Ensure the `browser_use` library is installed and compatible with your system. Contact the library maintainer for specific version requirements.

## Troubleshooting
- **File Not Found**: Ensure `concert.prompt.md` is in the project root.
- **API Errors**: Verify `OPENROUTER_API_KEY` is valid and rate limits are not exceeded.
- **Dependency Issues**: If `uv` fails, try `pip install browser_use python-dotenv openai` as a fallback, though `uv` is recommended for performance.
