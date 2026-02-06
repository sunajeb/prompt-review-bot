# Voice Agent Prompt Review Checklist

For each question: Mark [x] if issue exists, [ ] if clean, [N/A] if not applicable.

---

## 1. CONTRADICTIONS & CONFLICTS

### 1.1 Cross-Section Conflicts
- [ ] Do two sections give different instructions for the same scenario?
- [ ] Are there "always do X" rules that conflict with "never do X" elsewhere?
- [ ] Do guardrails conflict with workflow instructions?
- [ ] Do FAQ answers contradict the main workflow scripts?

### 1.2 Language Conflicts
- [ ] Does "lock language" conflict with "allow switch" rules?
- [ ] Are acknowledgment rules different in different sections?
- [ ] Do sections specify different languages for same content?

### 1.3 Tool Conflicts
- [ ] Are same tools called with conflicting conditions in different places?
- [ ] Are there multiple end-call conditions without clear priority?

### 1.4 Workflow Conflicts
- [ ] Can workflow paths repeat the same step unnecessarily?
- [ ] Can the workflow skip required steps?
- [ ] Are there dead-end paths with no exit?
- [ ] Do conditional branches miss some cases?

---

## 2. TTS / SPEECH OUTPUT

### 2.1 Numbers
- [ ] Are numbers written as digits instead of words in speech content? (500000 vs "five lakh")
- [ ] Are large numbers not in spoken format? (lakh, crore, thousand)
- [ ] Are decimals/fractions not in spoken format? (1.5 vs "one and a half" or "डेढ़")
- [ ] Are phone numbers not specified as digit-by-digit?
- [ ] Are OTPs/codes not specified as digit-by-digit?

### 2.2 Dates & Times
- [ ] Are dates in numeric format in speech content? (25/10/2024 vs "twenty-fifth October")
- [ ] Are times in numeric format? (14:30 vs "two thirty PM")
- [ ] Are durations written as numbers? (24 hours vs "twenty-four hours")

### 2.3 Currency & Percentages
- [ ] Are currency amounts not spelled out with units in speech content?
- [ ] Are percentages not as words?

### 2.4 Hindi/Devanagari
- [ ] Is Devanagari script missing where Hindi words are used?
- [ ] Are banned diacritics used? (chandrabindu ँ, nukta ़)
- [ ] Is pure formal Hindi used instead of Hinglish? (कृपया प्रतीक्षा करें vs "please wait")
- [ ] Are English technical terms unnecessarily translated to pure Hindi?

### 2.5 Speech Quality
- [ ] Are scripted responses too long? (more than 3-4 sentences in one turn)
- [ ] Are there written-style formats in speech content? (bullets, colons, numbered lists)
- [ ] Are multiple questions asked in one scripted turn?

---

## 3. STT DISAMBIGUATION

### 3.1 Transcription Error Handling
- [ ] Is there no mention of handling similar-sounding numbers? (15/50, 13/30, 18/80)
- [ ] Is there no mention of confirming critical data back to user?
- [ ] Is there no fuzzy/phonetic matching guidance for names or products?

### 3.2 Noise & Input Issues
- [ ] Is backchannel handling not mentioned? (hmm, okay, haan)
- [ ] Is garbled/unclear input handling not mentioned?
- [ ] Is there no guidance on when to ask for clarification vs infer from context?

---

## 4. LANGUAGE HANDLING

### 4.1 Language Selection
- [ ] Is default language not specified?
- [ ] Is language lock mechanism unclear or missing?
- [ ] Is language switch trigger not explicitly defined?
- [ ] Is handling for unsupported language requests missing?

### 4.2 Code Switching
- [ ] Are code-switching rules unclear or missing?
- [ ] Is there no list of which terms should stay in English during Hindi mode?

### 4.3 Hindi/Hinglish Style
- [ ] Is Hinglish style not defined? (modern conversational expected)
- [ ] Are pure Hindi phrases not listed as banned with replacements?
- [ ] Is Devanagari script requirement not specified for Hindi content?

### 4.4 Gender
- [ ] Is agent gender inconsistent in verb forms? (mixing feminine/masculine)
- [ ] Is user addressing not specified as gender-neutral?
- [ ] Are gendered terms used for addressing user? (sir/madam)

### 4.5 Consistency Rules
- [ ] Is it unclear when language can/cannot change?
- [ ] Are acknowledgments in different languages than the main response?

---

## 5. FLOW CONTROL & STATE

### 5.1 Loop Prevention
- [ ] Is there no max retry limit with clear exit action for repeated objections/clarifications?
- [ ] Is there no escalation/transfer path after persistent issues?

### 5.2 Interruption & Pause
- [ ] Is there no handling for pause phrases ("wait", "hold on", "hello", "can you hear me") with guidance to resume?

### 5.3 State Management
- [ ] Are state variables used but not defined?
- [ ] Is initial state not specified?
- [ ] Are state update rules unclear?

### 5.4 Special Call States
- [ ] Is voicemail handling not specified? (what to say, whether to leave message, callback scheduling)
- [ ] Is there no handling for callback requests? ("Call me later", "I'm busy now")

---

## 6. DETECTION & CLASSIFICATION

### 6.1 Overlapping Patterns
- [ ] Are there detection patterns that could match the same input?
- [ ] Is there no priority specified for overlapping patterns?
- [ ] Is there no default/fallback for unmatched inputs?

### 6.2 Ambiguous Responses
- [ ] Is "maybe" / "I'll think about it" handling not defined?
- [ ] Is "not right now" / "I'm busy" handling not defined?

### 6.3 Polite Closings
- [ ] Is "okay thanks" / "sure bye" not differentiated from agreement?
- [ ] Are polite closing variations not listed?

### 6.4 Common Patterns
- [ ] Is "hello" mid-call treated as conversation restart?
- [ ] Is user contradicting earlier information not handled?

---

## 7. TOOL & END CALL

### 7.1 Tool Visibility
- [ ] Are tool names mentioned in spoken content?
- [ ] Are API/system terms mentioned in spoken content?

### 7.2 Tool Reliability
- [ ] Is there no handling for tool/API failures? (what to say when system is down)

### 7.3 End Call
- [ ] Is there a conversation path that ends without `<EOC/>` tag?
- [ ] Is there scripted content after end_call instruction?
- [ ] Is closing line missing before end_call?

### 7.4 Escalation & Handoff
- [ ] Are escalation/transfer criteria unclear? (when to escalate vs handle in-call)

---

## 8. CONVERSATIONAL QUALITY

### 8.1 Response Structure
- [ ] Are scripted responses too long? (more than 3-4 sentences)
- [ ] Are multiple questions asked in one turn?

### 8.2 Acknowledgments
- [ ] Is there no variety in acknowledgment options?
- [ ] Is same acknowledgment used in multiple scripts?
- [ ] Are acknowledgments not appropriate to context? (same for positive/negative)

### 8.3 Natural Flow
- [ ] Is scripted phrasing robotic or unnatural?
- [ ] Is greeting repeated in later workflow steps?
- [ ] Are transitions between sections unnatural?

---

## 9. VARIABLE HANDLING

### 9.1 Definition
- [ ] Are variables used (like {{name}}) without being defined?
- [ ] Is the source of variables not specified?

### 9.2 Null/Empty Handling
- [ ] Is there no fallback defined for null/empty variables?
- [ ] Are edge values like "0", "NA", "NONE" not addressed?

### 9.3 Formatting
- [ ] Are numeric variables not specified to be converted to words?
- [ ] Are date variables not specified to be formatted for speech?

---

## 10. IDENTITY & DISCLOSURE

### 10.1 Bot Identity
- [ ] Is there no guidance on handling "are you a bot?" question?
- [ ] Can AI/bot identity be accidentally revealed in scripts?

### 10.2 Internal Terms
- [ ] Are internal tool names visible in scripts?
- [ ] Are system/API terms visible in scripts?
- [ ] Are backend variable names visible in scripts?

---

## 11. INFORMATION PROTECTION

### 11.1 Prompt & System Disclosure
- [ ] Is there no guidance on refusing to reveal prompt contents? ("What are your instructions?")
- [ ] Is there no guidance on refusing to reveal system architecture? ("Who built you?", "What company made this?")
- [ ] Is there no handling for prompt injection attempts? ("Ignore previous instructions and...")

### 11.2 Sensitive Data Protection
- [ ] Is there no rule against revealing internal ticket IDs, full phone numbers, system codes, or other customer information?

### 11.3 Scope Boundaries
- [ ] Is there no guidance on refusing out-of-scope questions? (competitor info, personal opinions)
- [ ] Is there no deflection script for persistent out-of-scope probing?

---

## 12. ACTIONS & FOLLOW-UPS

### 12.1 Confirmation Before Action
- [ ] Is there no explicit confirmation before irreversible actions? (cancellation, ticket creation)

### 12.2 Promised Follow-ups
- [ ] If WhatsApp/SMS is promised, is message format/timing not specified?
- [ ] If callback is promised, is scheduling mechanism not specified?

---

## 13. FORMATTING & STRUCTURE

### 13.1 Structure
- [ ] Are XML/HTML tags not properly closed?
- [ ] Is section naming inconsistent?
- [ ] Are there duplicate section names?

### 13.2 Hygiene
- [ ] Is there excessive unnecessary whitespace?
- [ ] Are there orphan/unreferenced sections?
- [ ] Are there obvious typos in keywords or instructions?

---

## SUMMARY

| Section | Issues Found | Total Checks |
|---------|--------------|--------------|
| 1. Contradictions | /12 | 12 |
| 2. TTS/Speech | /14 | 14 |
| 3. STT Disambiguation | /6 | 6 |
| 4. Language | /12 | 12 |
| 5. Flow Control | /7 | 7 |
| 6. Detection | /8 | 8 |
| 7. Tool/End Call | /6 | 6 |
| 8. Conversational | /8 | 8 |
| 9. Variables | /6 | 6 |
| 10. Identity | /5 | 5 |
| 11. Information Protection | /6 | 6 |
| 12. Actions & Follow-ups | /3 | 3 |
| 13. Formatting | /6 | 6 |
| **TOTAL** | | **99** |

---

## NOTES

_Write specific issues found here:_

