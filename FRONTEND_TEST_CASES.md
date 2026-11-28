
### Test 3.3: Edge Case - Borderline Decision

Steps:
1. Submit form with CIBIL score around 700:
   - Number of Dependents: 2
   - Education: Graduate
   - Self Employed: No
   - Annual Income: 1000000
   - Loan Amount: 500000
   - Loan Term: 10
   - CIBIL Score: 700
   - Residential Assets: 500000
   - Commercial Assets: 250000
   - Luxury Assets: 150000
   - Bank Assets: 500000

Expected Result:
- Decision is made (Approved or Rejected)
- Probability is close to 50%
- Results are clear

## API Endpoint Tests

### Test 4.1: Health Check Endpoint

Steps:
curl https://loan-lens-vkb3.onrender.com/health

Expected Result:
- Returns JSON with status: healthy
- model_loaded: true
- HTTP 200 status

### Test 4.2: API Docs Endpoint

Steps:
1. Visit https://loan-lens-vkb3.onrender.com/docs

Expected Result:
- Swagger UI loads
- Shows /api endpoint
- Allows trying out the API

### Test 4.3: Prediction API

Steps:
1. Send POST request to /api with valid data

Expected Result:
- Returns prediction result
- Contains status, prediction, and probabilities
- HTTP 200 status

## User Experience Tests

### Test 5.1: Multiple Submissions

Steps:
1. Submit form 5 times with different data
2. Each time: Wait for results, then modify form

Expected Result:
- Each submission works
- Results appear for each request
- No errors after multiple submissions
- Form remains usable

### Test 5.2: Error Recovery

Steps:
1. Submit form with invalid data
2. See error message
3. Clear and fill form correctly
4. Submit again

Expected Result:
- Error is recovered from
- Valid submission works
- Form is still usable

### Test 5.3: Long Form Completion

Steps:
1. Fill all 11 form fields
2. Take note of time
3. Submit and get results

Expected Result:
- Takes less than 1 minute to fill form
- Results appear within 2 seconds
- Good user experience

## Browser Compatibility

### Test 6.1: Chrome

Steps:
1. Open application in Chrome
2. Run all form tests

Expected Result:
- All features work
- No warnings in console
- Responsive design works

### Test 6.2: Firefox

Steps:
1. Open application in Firefox
2. Run all form tests

Expected Result:
- All features work
- No browser-specific issues
- Forms submit correctly

### Test 6.3: Safari

Steps:
1. Open application in Safari
2. Run all form tests

Expected Result:
- All features work
- No CSS issues
- Touch interactions work (mobile)

## Performance Tests

### Test 7.1: Page Load Time

Steps:
1. Open Chrome DevTools (F12)
2. Go to Network tab
3. Refresh page
4. Record load time

Expected Result:
- Initial page load: < 3 seconds
- All assets load successfully
- No failed requests (404 errors)

### Test 7.2: API Response Time

Steps:
1. Open Chrome DevTools
2. Go to Network tab
3. Submit prediction form
4. Check POST request to /api

Expected Result:
- API response: < 500ms
- No timeout errors
- Status 200 (success)

## Security Tests

### Test 8.1: Input Sanitization

Steps:
1. Try entering HTML/JavaScript in fields
2. Submit form

Expected Result:
- No script execution
- Input is treated as text
- No XSS vulnerabilities

### Test 8.2: HTTPS Connection

Steps:
1. Check URL in browser address bar
2. Click lock icon
3. View certificate

Expected Result:
- URL starts with https://
- Padlock icon is green
- Certificate is valid

## Post-Deployment Verification

After deploying to Render, run this checklist:

- Application loads at correct URL
- All form fields are visible and functional
- Submit button works
- Results display correctly
- Health check endpoint returns 200
- API documentation is accessible
- No console errors in browser
- Responsive design works on mobile
- API response time < 500ms
- HTTPS connection is secure
- Form validation works
- Multiple submissions work
- Results are accurate

All tests should pass before considering the deployment complete!
