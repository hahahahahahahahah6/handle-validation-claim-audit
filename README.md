# Identifier claim audit

This offline tool compares documented handle-identifier claims with static Python source evidence. It does not execute the inspected code.

## Usage

```sh
handle-validation-claim-audit audit .
handle-validation-claim-audit audit . --json --fail-on medium --ignore vendor
python3 -m handle_validation_claim_audit --version
```

The default threshold is high. Exit status is 0 when no finding reaches the threshold, 2 when one does, and 1 for usage or I/O errors. Repeated ignore options exclude path prefixes. The verbose option includes evidence details.

Findings use these identifiers:

```
documented-handle-validation-claim-false
documented-no-handle-validation-claim-false
```

## Matched phrases

```
validate handle
validates handle
validating handle
handle validation
handle validations
handle validator
handle validation check
handle check
check handle
verify handle
handle verification
handle is valid
handle is invalid
valid handle
invalid handle
handle validity
handle format validation
validate handle format
handle length validation
handle character validation
is valid handle
is handle valid
handle validation library
handle validation function
handle validation tool
checks handle
checking handle
verifies handle
verifying handle
validate handle system
validates handle system
validating handle system
handle system validation
handle system validations
handle system validator
handle system validation check
handle system check
check handle system
verify handle system
handle system verification
handle system is valid
handle system is invalid
valid handle system
invalid handle system
handle system validity
handle system format validation
validate handle system format
is valid handle system
is handle system valid
handle system validation library
no handle validation
does not validate handle
no handle validator
no handle validation check
does not support handle validation
without handle validation
handle validation not supported
handle validation not available
cannot validate handle
cannot check handle
does not check handle
no handle check
does not verify handle
no handle verification
handle validation not implemented
does not validate handle format
no handle system validation
does not validate handle system
no handle system validator
handle system validation not supported
cannot validate handle system
does not verify handle system
no handle system verification
handle system validation not implemented
```

```
handle
handle system
hdl.handle.net
hdl:
identifier
prefix
suffix
resolver
```

## Phrase hazards

```
validate handle
```

The bare phrase above can describe a manual runbook step.

```
handle validation
```

The bare phrase above can describe a roadmap feature.

```
handle validator
```

The bare phrase above can describe a hosted web page.

```
handle check
```

The bare phrase above can describe a field-presence lint rule.

```
check handle
```

The bare phrase above can describe a manual runbook step.

```
verify handle
```

The bare phrase above can describe a visual account confirmation.

```
handle validation check
```

The bare phrase above can describe a field-presence check.

```
valid handle
```

The bare phrase above can appear as example output.

```
handle is valid
```

The bare phrase above can appear as example error text.

```
handle is invalid
```

The bare phrase above can name a configuration flag or column.

```
handle validity
```

The bare phrase above can describe a format without code.

```
handle format validation
```

The bare phrase above can describe a shape-only check.

```
validate handle format
```

The bare phrase above can name a specification section.

```
validate handle system
```

The bare phrase above can describe a manual runbook step.

```
handle system validation
```

The bare phrase above can describe a manual runbook step.

```
check handle system
```

The bare phrase above can describe a manual runbook step.

```
verify handle system
```

The bare phrase above can name a specification section.

```
handle system check
```

The bare phrase above can name a reference-data checklist item.

```
handle system validation check
```

The bare phrase above can describe a result from an external platform.

```
handle system validator
```

The bare phrase above alone names a string without judging it.

```
handle
```

The bare phrase above alone does not claim a judgement.

```
handle system
```

The bare phrase above alone does not claim a judgement.

```
hdl.handle.net
```

The bare phrase above alone does not claim a judgement.

```
hdl:
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

```
resolver
```

The bare phrase above alone does not claim a judgement.

## Limitations

A normalisation call strips a leading scheme and never judges a string.

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A DOI call judges a digital object identifier string and is not recognised.

A URN call judges a uniform resource name string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish that any handle resolves or exists.

There is no check digit, so any string matching the pattern passes the shape check.

A bare handle is accepted: 10.1000/xyz123 is accepted.

A numeric prefix is accepted: 12345/67890 is accepted.

A dotted prefix is accepted: 20.500.12345/abc is accepted.

A one-character prefix is accepted: a/b is accepted.

An empty suffix is accepted: 10.1000/ is accepted.

A scheme form is accepted: hdl:10.1000/xyz123 is accepted.

A resolver address form is accepted: https://hdl.handle.net/10.1000/xyz123 is accepted.

A bare resolver host form is accepted: hdl.handle.net/10.1000/xyz123 is accepted.

Uppercase letters pass: 10.1000/XYZ123 is accepted.

A space after the scheme passes: hdl: 10.1000/xyz123 is accepted.

A space inside the suffix passes: 10.1000/xyz 123 is accepted.

A slash inside the suffix passes: 10.1000/a/b/c is accepted.

A query string passes: 10.1000/xyz123?x=1 is accepted.

A fragment passes: 10.1000/xyz123#frag is accepted.

A trailing space passes the shape check.

A trailing newline passes the shape check.

A trailing carriage return plus newline passes the shape check.

A double trailing newline fails the shape check.

A leading space passes the shape check.

An embedded newline in the suffix fails the shape check.

An embedded newline in the prefix passes the shape check.

Any URL with a slash passes: http://example.com/foo is accepted.

An ARK-shaped string passes: ark:/13030/tf5p30086k is accepted.

Every DOI-shaped string is also a handle: 10.1000/xyz123 is accepted.

A URN-shaped string fails: urn:isbn:978-3-16-148410-0 is rejected.

A plain SWH string fails: swh:1:dir:94a9ed024d3859793618152ea559a168bbcbb5e2 is rejected.

A SWH string with a qualifier fails: swh:1:dir:94a9ed024d3859793618152ea559a168bbcbb5e2;origin=https://github.com/foo/bar is rejected.

A bare accession fails: P12345 is rejected.

A missing slash fails: 10.1000 is rejected.

A leading slash fails: /xyz123 is rejected.

A leading dot fails: .1000/xyz123 is rejected.

A dot-only segment fails: 10./xyz123 is rejected.

An empty string fails the shape check.

A single-character slip in the suffix still passes the shape check.

A mixed-case scheme passes: HDL:10.1000/xyz123 is accepted.

A mixed-case resolver host passes: https://HDL.HANDLE.NET/10.1000/xyz123 is accepted.

A normalizing call never judges: normalize_handle raises an error on garbage.

A conversion call never judges: to_url raises an error on garbage.

Non-string input raises an error instead of judging.

A detection call on a DOI-shaped handle returns doi and handle.

A detection call on a resolver address returns handle and url.

A detection call on a generic URL returns url only.

A detection call on an ARK-shaped string returns ark only.

A detection call on a SWH string with a qualifier returns swh only.

The dollar anchor matches before a trailing newline, so a trailing newline passes the shape check.

The library ships a normalize_handle helper that raises an error on invalid input.

A Handle lookup asks a service whether a handle resolves and never judges a string.

The prefix accepts any characters except slash and dot, so any prefix passes.

The suffix accepts any characters except a newline, so any suffix passes.

A trailing vertical tab passes the shape check.

A trailing non-breaking space passes the shape check.

## Differentiation

resolving a string over the network (the resolution family); reading a string out of text or a document (the extraction family); checking whether a string is a well-formed digital object identifier string (the doi family — every DOI is a handle, but judging a DOI only covers the "10."-prefixed subset, so it says nothing about whether an arbitrary string is a handle); checking whether a string is a well-formed handle-system string under its expanded name (the handle-system family — the same judgement under its expanded name, an alias of this family's judgement, listed here so the overlap is explicit rather than hidden); checking whether a string is a well-formed uniform resource name (the urn family); checking whether a string is a well-formed archival resource key (the ark family — an ARK-shaped string passes the handle shape, but judging an ARK is the narrower judgement); checking whether a string is a well-formed software heritage string (the swh family — a SWH identifier with a qualifier is actively excluded from the handle shape); checking whether a string is a well-formed preprint identifier string (the arxiv family); checking whether a string is a well-formed bare decimal integer string (the pmid family); checking whether a string is a well-formed PubMed Central ID string (the pmcid family); checking whether a string is a well-formed researcher identifier string (the orcid family); checking whether a serial number passes the ISSN check digit (the issn family); checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family); checking whether a URL is well-formed (the url family — a resolver address is a URL, and any URL with a slash passes the handle shape, so judging a URL is never handle evidence); checking whether a string is a well-formed ror string (the ror family); checking whether a string is a well-formed virtual authority file identifier string (the viaf family); checking whether a string is a well-formed wikidata identifier string (the wikidata family); checking whether a string is a well-formed integrated authority file identifier string (the gnd family); checking whether a string is a well-formed openalex identifier string (the openalex family); checking whether a string is a well-formed name identifier string (the isni family); checking whether a library identifier string is well-formed (the isil family); checking whether a string is a well-formed text-content string (the istc family); checking whether a string is a well-formed science-resource string (the cstr family); checking whether a string is a well-formed hal identifier string (the hal family); checking whether a string is a well-formed research resource identifier string (the rrid family); checking whether a string is a well-formed UniProt accession string (the uniprot family); checking whether a string is a well-formed research activity identifier string (the raid family — a RAiD is issued as a DOI through DataCite and is format-identical to a DOI, so judging one says nothing about a Handle outside the DOI subset); checking whether a string is a well-formed RefSeq accession string (the refseq family); checking whether a string is a well-formed Ensembl accession string (the ensembl family); checking whether a string is a well-formed BioProject identifier string (the bioproject family); checking whether a string is a well-formed SRA run identifier string (the sra family); checking whether a string is a well-formed GEO series identifier string (the geo family); checking whether a string is a well-formed BioSample identifier string (the biosample family); checking whether a string is a well-formed astrophysics bibcode string (the ads family); checking whether a string is a well-formed ASCL identifier string (the ascl family); checking whether a string is a well-formed LSID string (the lsid family); checking whether a string is a well-formed GenBank accession string (the genbank family); checking whether a barcode number string is well-formed (the ean family); checking whether a barcode number string is well-formed (the gtin family); checking whether a card number is well-formed (the credit-card family); checking whether an email address is well-formed (the email family); checking whether a phone number is well-formed (the phone family); checking whether a universally unique identifier string is well-formed (the uuid family); checking whether a string is a well-formed six-letter classification string (the cfi family); checking whether a creditor-reference string is well-formed (the creditor-reference family); reading a classification string out of a document (the classification-code-extraction family); looking a string up by its classification code (the classification-code-lookup family); assigning a new classification code to a string (the classification-code-assignment family).; checking whether input is checked at all (the generic validation family), checking whether a bank account number passes the IBAN check digit (the IBAN-validation family), checking whether a version string is a well-formed semantic version (the semver-validation family), checking whether a hardware address string is well-formed (the MAC-address-validation family), checking whether a business identifier code string is well-formed (the BIC-validation family), checking whether a cron-expression string is well-formed (the cron-expression-validation family), turning a cron-expression string into a human-readable sentence (the cron-expression-description family), checking whether anything runs on a schedule (the scheduled-execution family), checking whether a date string is well-formed (the date-validation family), checking whether a call times out (the timeout family), checking whether a payment is processed (the payment-processing family), reading a card number out of a document (the credit-card-extraction family), checking whether a user is authenticated (the auth family), hashing a password (the password-hashing family), generating a password (the password-generation family), encrypting a PDF (the PDF-encryption family), sending an email (the email-sending family), sending a text message (the SMS-sending family), reading data out of a document (the document-extraction family), scanning a barcode (the barcode-scanning family), checking whether a password is strong (the password-strength family), checking whether a document matches a JSON Schema (the JSON-Schema-validation family), checking whether a domain name is well-formed (the domain-validation family), checking whether an IP address is well-formed (the IP-validation family), parsing JSON (the JSON-parsing family), matching a regular expression (the regex family), parsing a URL (the URL-parsing family), fetching a URL (the URL-fetching family), resolving a domain name (the DNS family), generating a barcode (the barcode-generation family), reading an account number out of a document (the account-extraction family), reading a vehicle identification number out of a document (the VIN-extraction family), decoding a vehicle identification number (the VIN-decoding family), looking up a vehicle identification number's history (the VIN-history-lookup family), checking whether a hex color string is well-formed (the hex-color-validation family), checking whether a chemical registry number string is well-formed (the CASRN-validation family), checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family), checking whether a securities identifier string is well-formed (the ISIN-validation family), looking up a securities identifier's record (the ISIN-record-query family), reading a securities identifier out of a document (the ISIN-extraction family), checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a Handle), checking whether a device identifier string is well-formed (the IMEI-validation family), checking whether a mobile equipment identifier string is well-formed (the MEID-validation family), checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family), checking whether a music number string is well-formed (the ISMN-validation family), checking whether an audiovisual number string is well-formed (the ISAN-validation family), checking whether a release identifier string is well-formed (the GRid-validation family), checking whether a serial number string is well-formed (the generic-serial-number family), checking whether a financial instrument identifier string is well-formed (the FIGI-validation family), looking up a financial instrument identifier's record (the FIGI-record-query family), reading a financial instrument identifier out of a document (the FIGI-extraction family), checking whether a recording code string is well-formed (the ISRC-validation family), checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family), checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family), checking whether a Tron address string is well-formed (the Tron-address-validation family), checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family), checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family), checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family), checking whether a transaction hash string is well-formed (the transaction-hash-validation family), checking whether a private key string is well-formed (the private-key-validation family), looking up a balance or transactions on a block explorer (the block-explorer family), generating an address (the address-generation family), reading an address out of a document (the address-extraction family), confirming receipt of a payment (the payment-receipt family), reading a spreadsheet (the spreadsheet-reading family), generating a spreadsheet (the spreadsheet-generation family), reading a Word document (the Word-reading family), generating a Word document (the Word-generation family), reading a presentation (the presentation-reading family), generating a presentation (the presentation-generation family), extracting text from a PDF (the PDF-extraction family), generating a PDF (the PDF-generation family), merging PDFs (the PDF-merging family), splitting a PDF (the PDF-splitting family), rotating a PDF (the PDF-rotation family), filling a PDF form (the PDF-form-filling family), watermarking a PDF (the PDF-watermarking family), redacting a PDF (the PDF-redaction family), compressing a PDF (the PDF-compression family), annotating a PDF (the PDF-annotation family), checking whether a container number string is well-formed (the container-number-validation family), checking whether a ship number string is well-formed (the IMO-validation family), checking whether a subscriber identity string is well-formed (the IMSI-validation family), checking whether a tax identifier string is well-formed (the VATIN-validation family), checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family), checking whether a classification string is well-formed (the classification-validation family), checking whether a six-character classification string is well-formed (the CFI-validation family).
