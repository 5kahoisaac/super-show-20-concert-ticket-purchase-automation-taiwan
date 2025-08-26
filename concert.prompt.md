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
     - If a UI modal present, check the checkbox with text like "我已閱讀並了解" and click the "確認" (Submit) button nearby, otherwise skip it.
     - Input "10" into the input field with placeholder "請輸入倒數秒數" (Enter Countdown Seconds).
     - Click the "開始倒數計時" (Start Countdown) button.

2. **Handle Queuing**:
   - If the page shows queuing content (e.g., countdown timer, queue status), monitor until resolved.
   - Wait for the main ticketing page to load, identified by a button with text like "立即購票" (Buy Now).

3. **Initiate Ticket Purchase**:
   - Locate and click the "立即購票" (Buy Now) button if there is no `<table>` element lists concert time slots. If not visible, wait up to 30 seconds, checking every 5 seconds.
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
