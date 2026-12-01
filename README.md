# Mexican personal identifier claim audit

This offline tool audits documented claims against Python source without executing it. It checks documentation prose and reports mismatches with static evidence. It does not establish whether a person exists or a number was issued.

Install and run:

```sh
python3 -m pip install curp-validation-claim-audit
curp-validation-claim-audit audit .
python3 -m curp_validation_claim_audit audit . --json
```

Use `--fail-on medium` to include test-only findings in the exit threshold. Use `--ignore PREFIX` repeatedly to omit paths. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

Finding identifiers:

```
documented-curp-validation-claim-false
documented-no-curp-validation-claim-false
```

## Matched phrases

```
validate curp
validates curp
validating curp
curp validation
curp validations
curp validator
curp validation check
validate curp number
validates curp number
validating curp number
curp number validation
curp number validator
curp number check
check curp number
verify curp number
curp number verification
curp check
check curp
checks curp
checking curp
curp checker
verify curp
verifies curp
verifying curp
curp verification
curp is valid
curp is invalid
valid curp
invalid curp
curp validity
curp format validation
validate curp format
curp length validation
curp character validation
is valid curp
is curp valid
curp validation library
curp validation function
curp validation tool
curp number is valid
valid curp number
invalid curp number
curp number validity
validate curp number format
curp number format validation
curp number validation check
checks curp number
checking curp number
verifies curp number
verifying curp number
no curp validation
does not validate curp
no curp validator
no curp validation check
does not support curp validation
without curp validation
curp validation not supported
curp validation not available
cannot validate curp
cannot check curp
does not check curp
no curp check
does not verify curp
no curp verification
curp validation not implemented
does not validate curp format
does not check curp number
no curp number validation
does not validate curp number
no curp number check
does not verify curp number
no curp number verification
does not validate curp number format
cannot validate curp number
```

## Differentiation

This audit does not cover the following families:

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an 18-character Mexican personal identifier)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts an all-digit string without judging anything about it — and it matches the 8-digit '12345678', the 9-digit '123456789', and the 18-digit '123456789012345678' just as happily)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return True for the 10-digit string '9999999999', so a bare ISBN call accepts a 10-digit string without judging anything about it — but both return False for 'BOXW310820HNERXN09' and for '12345678')
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns None for every Mexican probe string, so a bare ROR call never even accepts a Mexican-shaped string)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for every 5–9 digit string such as '12345678', so a bare VIAF call accepts the 8-digit '12345678' without judging anything about it)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for every Mexican probe string, so a bare GND call never even accepts a Mexican-shaped string — but it matches a prefix of the 18-digit all-digit string, so a bare GND call accepts a digit-only string without judging anything about it)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Mexican number's check is a weighted mod-10 digit over a 37-character alphabet, not a Luhn digit, so a bare Luhn call never even computes the right check for a Mexican number)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an 18-character Mexican personal identifier; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an 18-character Mexican personal identifier)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about an 18-character Mexican personal identifier; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about an 18-character Mexican personal identifier; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about an 18-character Mexican personal identifier; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about an 18-character Mexican personal identifier; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about an 18-character Mexican personal identifier; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no letter at all, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 10- or 12-digit Swedish personal identity number string is well-formed (the personnummer-validation family — a personnummer is a 10- or 12-digit Swedish number with a birth date and a Luhn check digit, and judging one says nothing about an 18-character Mexican personal identifier; covered in R327)
- checking whether a 9-character Spanish foreigner identity number string is well-formed (the NIE-validation family — an NIE is a 9-character identifier starting with X, Y, or Z with a mod-23 check letter, and judging one says nothing about an 18-character Mexican personal identifier — the library rejects every Mexican-shaped string as an NIE)
- checking whether a 9-character Spanish tax identifier string is well-formed (the NIF-validation family — a NIF is a 9-character Spanish tax identifier covering personal numbers, foreigner numbers, and company numbers, and judging one says nothing about an 18-character Mexican personal identifier as such — the NIF route calls the personal-number route internally for digit-leading numbers, but a lone NIF call judges a tax identifier, never a Mexican personal identifier)
- checking whether a 9-character Spanish company tax number string is well-formed (the CIF-validation family — a CIF is a 9-character identifier starting with a letter, and judging one says nothing about an 18-character Mexican personal identifier — the library rejects every Mexican-shaped string as a CIF)
- checking whether a Spanish VAT number string is well-formed (the Spanish-VAT-validation family — a Spanish VAT number IS a NIF with an optional ES prefix, and judging one says nothing about an 18-character Mexican personal identifier as such — the VAT module is the NIF module, so a lone VAT call judges a VAT number, never a Mexican personal identifier)
- checking whether a Spanish postal code string is well-formed (the Spanish-postal-code-validation family — a Spanish postal code is five digits, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account number, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Spanish energy supply-point code string is well-formed (the CUPS-validation family — a CUPS is a 20–22 character code, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Spanish IBAN string is well-formed (the Spanish-IBAN-validation family — a Spanish IBAN is ES plus 22 digits, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Spanish cadastral reference string is well-formed (the referencia-catastral-validation family — a referencia catastral is a 20-character property code, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a Spanish administrative activity code string is well-formed (the CAE-validation family — a CAE is a Spanish activity code, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a 7–8 digit Argentine personal identity number string is well-formed (the Argentine-DNI family — an Argentine DNI is 7–8 digits with no letter at all, and judging one says nothing about an 18-character Mexican personal identifier — the two share only the name)
- checking whether a 9-digit Portuguese tax identifier string is well-formed (the Portuguese-NIF-validation family — a Portuguese NIF is 9 digits, and judging one says nothing about an 18-character Mexican personal identifier)
- checking whether a French tax identifier string is well-formed (the French-NIF-validation family — a French NIF is a different identifier from an 18-character Mexican personal identifier)
- checking whether an Algerian tax identifier string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a different identifier from an 18-character Mexican personal identifier)
- checking whether a Spanish personal identity document number string is well-formed (the DNI-validation family — a DNI is an 8-digit-plus-letter Spanish personal number with a mod-23 check letter, and judging one says nothing about an 18-character Mexican personal identifier; covered in R328)
- checking whether a 12- or 13-character Mexican tax number string is well-formed (the RFC-validation family — an RFC is a 12- or 13-character Mexican tax number with a name-derived prefix and a birth-date or incorporation date, and judging one says nothing about an 18-character Mexican personal identifier — the library rejects every Mexican-shaped string as an RFC)
- checking whether a Mexican VAT number string is well-formed (the Mexican-VAT-validation family — a Mexican VAT number IS an RFC, and judging one says nothing about an 18-character Mexican personal identifier as such — the VAT module is the RFC module, so a lone VAT call judges a VAT number, never a Mexican personal identifier)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Mexican personal identifier (the record-lookup family)
- reading a Mexican personal identifier out of text or a document (the extraction family)
- generating a Mexican personal identifier (the generation family)

## Documented matching hazards

```
validate curp
```

The bare wording above is deliberately a CURPVALIDATION wording: in tool docs it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp validation
```

The bare wording above is deliberately a CURPVALIDATION wording: in tool docs it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp validator
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names code which judges whether Mexican personal-identifier strings are well-formed Mexican numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp check
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check curp
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify curp
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp verification
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate curp number
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp number validation
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid curp
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names a Mexican personal-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp is valid
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp is invalid
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp validity
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp format validation
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate curp format
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp number check
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check curp number
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify curp number
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string is a well-formed Mexican number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate curp number format
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names judging whether a Mexican personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
curp number is valid
```

The bare wording above is deliberately a CURPVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "curp" on its own is deliberately NOT in the lists: naming the identifier says nothing about judging whether a Mexican personal-identifier string is well-formed.

The wording "curp number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "Clave Única de Registro de Población" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed Mexican number.

The wording "RFC" on its own is deliberately NOT in the lists: naming a tax number says nothing about judging whether a string is a well-formed Mexican personal identifier — an RFC is 12 or 13 characters, and the library rejects every Mexican-shaped string as an RFC.

The wording "homonymy digit" on its own is deliberately NOT in the lists: naming a component of the identifier says nothing about judging whether a string is a well-formed Mexican number — the homonymy character also encodes the birth century, and naming it never judges the whole string.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Mexican number — any 17-character string can have a check digit computed for it without being judged.

The wording "mod 10" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Mexican number — the Mexican check is a weighted mod-10 digit, and a bare mod-10 computation never compares the digit against a pasted one.

A stdnum.mx.curp compact call is NOT evidence: it strips hyphens, underscores, and spaces and surrounding whitespace, uppercases the letters, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('BOXW310820HNERXN09') returns 'BOXW310820HNERXN09' — and it does NOT uppercase, so clean('boxw310820hnerxn09') returns 'boxw310820hnerxn09' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp calc_check_digit call is NOT evidence: it computes str((10 - sum(_alphabet.index(c) * (18 - i) for i, c in enumerate(number[:17])) % 10) % 10) for the first 17 characters of any string — a 4-character input, an empty input, an input containing '&' — and never compares the computed digit against a pasted digit, so computing a check digit judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

The check-digit alphabet contains '&', but validate rejects '&': calc_check_digit accepts '&' (it is index 24 in the alphabet), so a program which computes a check digit for a string containing '&' gets a digit back, while validate rejects the same string with InvalidFormat — the computation and the judgement disagree about which characters exist. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function in the Mexican module: hasattr is False — the reverse of personnummer, where format IS compact — so there is no re-presentation call in the module to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.

There is NO checksum function in the Mexican module: hasattr is False — unlike BSN, where the check computation is a public function named checksum — so there is no check-computation call in the module to mistake for a judgement, and the check computation is the public calc_check_digit instead, which only computes a digit and never compares it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp get_birth_date call is NOT evidence: it extracts the birth date from the string — datetime.date(1931, 8, 20) for the canonical example — and never judges the whole string, and it raises a raw ValueError on a short input rather than a ValidationError, so it is not even a validation-shaped call. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp get_gender call is NOT evidence: it extracts 'M' or 'F' from the gender letter and never judges the whole string, and it raises a raw IndexError on a short input rather than a ValidationError, so it is not even a validation-shaped call. That is a deliberate choice; the call shape is the fingerprint.

There is NO regexp exported by the Mexican module: a case-insensitive grep of the installed stdnum source finds zero "regexp" hits in stdnum/mx or stdnum/util.py — so a regexp-shaped call cannot be a route at all, per the R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.rfc validate / is_valid call is NOT evidence: it judges a 12- or 13-character Mexican tax number (RFC), never a CURP — and it rejects every CURP-shaped string with InvalidLength, and its check-digit test is OFF by default while CURP's is ON, so an RFC pass says nothing about a Mexican personal identifier on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.vat validate / is_valid call is NOT evidence: it judges a Mexican VAT number, never a CURP as such — and stdnum.mx.vat IS stdnum.mx.rfc, the same module object, so a VAT number built from a well-formed identifier's digits is still too long for an RFC and fails with InvalidLength. That is a deliberate choice; the call shape is the fingerprint.

The personalid alias is the SAME module as curp, not a second route: stdnum.mx.personalid IS stdnum.mx.curp, so a personalid validate / is_valid call DOES judge a CURP — but only through `from stdnum.mx import personalid` or the mx.personalid attribute after `import stdnum.mx`, because the dotted import path `import stdnum.mx.personalid` does not exist and raises ModuleNotFoundError. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ar.dni / pt.nif / fr.nif / dz.nif validate / is_valid call is NOT evidence: each judges its own country's identifier, never a Mexican personal identifier — the Argentine DNI is 7–8 digits with no letter, the Portuguese NIF is 9 digits, the French NIF is 13 digits, and the Algerian NIF is 15 digits, and each rejects 'BOXW310820HNERXN09'. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.dni validate / is_valid call is NOT evidence: it judges an 8-digit-plus-letter Spanish personal number, never a CURP — and it rejects every CURP-shaped string with InvalidFormat, so a DNI route never counts as CURP evidence and a CURP route never counts as DNI evidence. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.nif / nie / cif validate / is_valid call is NOT evidence: each judges its own 9-character Spanish identifier — a tax identifier, a foreigner number starting with X, Y, or Z, a company tax number starting with a letter — never a CURP, and each rejects every CURP-shaped string with InvalidFormat. That is a deliberate choice; the call shape is the fingerprint.

The other stdnum.es modules are NOT evidence: a cae, ccc, cups, iban, postal_code, or referenciacatastral validate / is_valid call judges its own Spanish identifier — a CAE, a bank account, a supply-point code, an IBAN, a postal code, a cadastral reference — never a CURP, and each rejects 'BOXW310820HNERXN09'. That is a deliberate choice; the call shape is the fingerprint.

validators ships NO curp route at all: hasattr is False for curp and mx_curp and a source grep finds zero "curp" hits, so there is NO second library route to cross-check against — unlike DNI, where validators.es_nif accepts every valid DNI — and the stdnum leniency on spaced, hyphenated, and underscored input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '12345678' without judging anything about it — and it matches the 9-digit '123456789' and the 18-digit '123456789012345678' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf call on its own is NOT evidence: it returns True for every 5–9 digit string, so it accepts '12345678' without judging anything about it — and it returns False for every 10-digit string, so it never even accepts a full Mexican-shaped string with its letters. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it returns None for every Mexican probe string, so it never even accepts a Mexican-shaped string — but it DOES match a prefix (span (0, 10)) of the 18-digit all-digit string, so a bare GND call accepts a digit-only string without judging anything about it — unlike DNI, where it returns None for every probe string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_isbn / is_isbn10 call on its own is NOT evidence: it returns True for '9999999999', so it accepts a 10-digit string without judging anything about it — but it returns False for 'BOXW310820HNERXN09' and for '12345678', so it never even accepts a Mexican-shaped string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every Mexican probe string, so it never even accepts a Mexican-shaped string — and it judges handle shape, never an 18-character Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for 'BOXW310820HNERXN09' and for '12345678', so neither accepts a Mexican-shaped string — and each judges IRI grammar, never an 18-character Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a Mexican personal identifier — and from_natid builds an ISIN from a national identifier rather than judging one, so from_natid('MX', 'BOXW310820HNERXN09') returns 'MXBOXW310820HNERXN096' without judging anything, and a lone validators.isin call is NOT evidence either, because it judges a 12-character ISIN, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a Mexican personal identifier — the two share the personal identifier idea but use a different length and a different check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted Mexican number's digit, so computing CPF check digits judges nothing about a pasted Mexican number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel validate / is_valid call is NOT evidence: it judges an 11-digit PESEL with a birth-date code and one check digit, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale validate / is_valid call is NOT evidence: it judges a 16-character Italian tax code, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.bsn validate / is_valid call is NOT evidence: it judges a 9-digit Dutch number with an elfproef check, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer validate / is_valid call is NOT evidence: it judges a 10- or 12-digit Swedish personal number with a birth date and a Luhn check, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A SIREN validation call on its own is NOT evidence: it judges a 9-digit French identifier with a Luhn check digit, a different length from a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A NIP validation call on its own is NOT evidence: it judges a 10-digit Polish tax number with a weighted checksum, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A REGON validation call on its own is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.orgnr validate / is_valid call is NOT evidence: it judges a 10-digit Swedish company number by Luhn only, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.vat validate / is_valid call is NOT evidence: it judges a Swedish VAT number built from an orgnr plus the digits 01, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.postnummer validate / is_valid call is NOT evidence: it judges a Swedish postal code, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.dk.cpr validate / is_valid call is NOT evidence: it judges a Danish citizen number with a day-first date, no checksum leg, and a future-date rejection, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.iva validate / is_valid call is NOT evidence: it judges an 11-digit Italian VAT number with a Luhn check digit and a province code, never a Mexican personal identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid / calc_check_digit call is NOT evidence: the Mexican check is a weighted mod-10 digit over a 37-character alphabet, not a Luhn digit, so a bare Luhn call never even computes the right check for a Mexican number — luhn.validate('BOXW310820HNERXN09') raises InvalidFormat and luhn.validate('310820') raises InvalidChecksum. That is a deliberate choice; the call shape is the fingerprint.

NO repeated-pattern string can validate, and neither can the all-zero string: 'AAAAAAAAAAAAAAAAAA' and '000000000000000000' both raise InvalidFormat, so a program which relies on the library rejects a repeated pattern and the all-zero number as malformed Mexican numbers — unlike the DNI family, where the all-zero number and repeated patterns validate, because the CURP shape mixes letters and digits and no single character satisfies both. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format, and short strings are NOT zero-padded, unlike the BSN family: validate('') raises InvalidLength because the length leg fires first, and validate('BOXW310820HNERXN0') raises InvalidLength and validate('BOXW310820HNERXN') raises InvalidLength, because compact never pads its input — so a program which relies on the library alone reports an empty input as a length failure and rejects a short pasted form instead of padding it into a passing number. That is a deliberate choice; the call shape is the fingerprint.

The legs fire in order length, then format, then component, then checksum: 'BEML851301HDFRRL0' raises InvalidLength, 'BEM1851301HDFRRL09' raises InvalidFormat, 'BEML850101HXXRRL08' raises InvalidComponent, and 'BOXW310820HNERXN00' raises InvalidChecksum, so a program which relies on the library alone reports the first failing leg, not the most specific one — and the checksum leg is skipped entirely when validate_check_digits is False, so a program which passes that flag accepts a number with a wrong check digit as valid. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'BOXW310820HNERXN09'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['BOXW310820HNERXN09', 'X']) are all False, because validate raises InvalidFormat, InvalidLength, InvalidChecksum, or InvalidComponent for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['BOXW310820HNERXN09']) is True and is_valid({'BOXW310820HNERXN09': 1}) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the passing string as the passing string itself. That is a deliberate choice; the call shape is the fingerprint.

A Mexican number lookup call on its own is NOT evidence: fetching a person's name or record from a Mexican registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A Mexican number generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, or whether any person was actually issued the number, and it never checks anything but the letters, the date, the gender, the state, and the digit, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, underscored, or Unicode-dashed form and compacts it — a pasted 'BOXW 310820 HNERXN09' validates as 'BOXW310820HNERXN09', a pasted 'BOXW-310820-HNERXN-09' validates as 'BOXW310820HNERXN09', a pasted 'BOXW_310820_HNERXN_09' validates as 'BOXW310820HNERXN09', a pasted 'BOXW–310820HNERXN09' validates as 'BOXW310820HNERXN09', a pasted 'BOXW\u00a0310820HNERXN09' validates as 'BOXW310820HNERXN09', and a pasted fullwidth-digit form validates as 'BOXW310820HNERXN09' — while the same route rejects a dotted form, a slashed form, a colon-separated form, an equals-separated form, an inner-tab form, a zero-width-space form, and a plus-prefixed form, so a program which relies on stdnum alone accepts numbers typed with spaces, hyphens, underscores, en dashes, non-breaking spaces, and fullwidth digits but not dots, slashes, colons, equals signs, inner tabs, zero-width spaces, or a leading plus. A lowercase letter is accepted and uppercased, but a fullwidth letter is not mapped: validate('boxw310820hnerxn09') returns 'BOXW310820HNERXN09', while a fully fullwidth CURP raises InvalidFormat, because compact uppercases the letters but the fullwidth letters stay fullwidth and do not match the format — so a program which relies on stdnum alone accepts a lowercase pasted CURP but rejects a fullwidth one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route DOES strip a trailing newline, carriage return, or tab: a pasted number with a trailing newline validates as 'BOXW310820HNERXN09', so a program which relies on stdnum alone accepts a number pasted with a trailing newline — like the DNI family, unlike the personnummer family, where a trailing newline raises InvalidLength. That is a deliberate choice; the call shape is the fingerprint.

A CURP containing Ñ fails even though Ñ appears in Mexican names: validate('BOXW310820HNERX\u00d109') raises InvalidFormat and validate('\u00d1OXW310820HNERXN09') raises InvalidFormat, because the regex and the 37-character check alphabet contain no Ñ — so a program which relies on the library alone rejects a CURP typed with Ñ instead of accepting the name as written. That is a deliberate choice; the call shape is the fingerprint.

The component leg rejects more than shape: a CURP whose first four letters form a blacklisted word fails with InvalidComponent even when its shape and check digit are right, a CURP whose state code is not one of the 33 fails the same way, and a CURP whose birth date is not a real calendar date fails the same way — and the homonymy character sets the century, so Feb 29 2000 passes while Feb 29 1900 fails — so a program which relies on the library alone rejects a CURP for offensiveness, for an unknown state, or for an impossible date, not just for a bad shape or a bad digit. That is a deliberate choice; the call shape is the fingerprint.

English-language Mexican claims are niche: a Mexican personal identifier is a Mexico identifier, so English-language docs claiming Mexican number checks are rarer than English-language docs claiming ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is one, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.
