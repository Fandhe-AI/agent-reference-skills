---
source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/fpe_functions
---

# FPE functions

## Signature / Usage

GoogleSQL for BigQuery supports the following Format-Preserving Encryption (FPE)
functions.
For a description of how the FPE functions work, see [FPE concepts](https://docs.cloud.google.com/bigquery/docs/fpe-concepts).

### Function list

| Name | Summary |
|---|---|
| [`FPE_DECRYPT`](#fpe_decrypt) | Decrypts an `ARRAY<INT64>` value that was encrypted with NIST FF1 format-preserving encryption. |
| [`FPE_ENCRYPT`](#fpe_encrypt) | Encrypts an `ARRAY<INT64>` value with NIST FF1 format-preserving encryption, keeping its length and digit range. |
| [`KEYS.KEYSET_CHAIN`](#keyskeyset_chain) | Produces a Tink keyset that's encrypted with a Cloud KMS key. |
| [`KEYS.NEW_KEYSET`](#keysnew_keyset) | Gets a serialized keyset containing a new key based on the key type. |
| [`KEYS.NEW_WRAPPED_KEYSET`](#keysnew_wrapped_keyset) | Creates a new keyset and encrypts it with a Cloud KMS key. |

### `FPE_DECRYPT`

```googlesql
FPE_DECRYPT(keyset, data[, tweak])
FPE_DECRYPT(KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset), data[, tweak])
```

**Description**

Decrypts data using the
[National Institute of Standards and Technology (NIST)](https://csrc.nist.gov/pubs/sp/800/38/g/upd1/final) FF1
Format-Preserving Encryption (FPE) algorithm.

**Definitions**

- `keyset`: a serialized raw (cleartext) `BYTES` keyset returned by a `KEYS`
  function such as [`KEYS.NEW_KEYSET`](#keysnew_keyset),
  or a `STRUCT` returned directly by [`KEYS.KEYSET_CHAIN`](#keyskeyset_chain)
  for a wrapped keyset. The keyset contains a
  [Tink keyset](https://developers.google.com/tink/design/keysets) with an FF1 cryptographic key permanently
  configured for one `radix` and one `input_length` (you can't reuse a keyset
  across values with different lengths or radices).

  - A raw keyset contains unencrypted cryptographic key material directly in
    SQL. Use this option only for testing. You can generate a raw keyset by
    using the [`KEYS.NEW_KEYSET` function](#keysnew_keyset).

  - A wrapped keyset contains a Cloud KMS-wrapped key encrypted using
    [Cloud KMS envelope encryption](https://cloud.google.com/kms/docs/envelope-encryption). You can
    generate a wrapped keyset by using the
    [`KEYS.NEW_WRAPPED_KEYSET` function](#keysnew_wrapped_keyset). You can't pass a
    wrapped keyset directly as a `BYTES` `keyset`; you must pass it using the
    [`KEYS.KEYSET_CHAIN` function](#keyskeyset_chain).

  - The radix is the number of unique characters in the allowed alphabet. For
    example, the radix is `10` for decimal digits (0-9), and `62` for
    alphanumeric (0-9, A-Z, a-z) characters.

  - The input length is the fixed number of characters or digits per value. For
    example, the input length is `6` for the middle digits of a credit card or
    an airline booking code, and `9` for US Social Security numbers (SSNs).

- `data`: an `ARRAY<INT64>` that contains the ciphertext data to decrypt. Each
  element must be an integer in the range `[0, radix - 1]`, and
  `ARRAY_LENGTH(data)` must match the `input_length` configured in `keyset`. If
  `data` contains a `NULL` element, contains an integer outside
  `[0, radix - 1]`, or has a length that doesn't match `input_length`, the
  function returns an error, or it returns `NULL` when it's called with the
  `SAFE.` prefix.

- `tweak`: a `BYTES` value that contains the tweak used during encryption.
  To decrypt data accurately, you must provide the same tweak value that
  was used during encryption. Because FF1 doesn't include an authentication
  tag, passing a different tweak during decryption doesn't fail with an error.
  Instead, it silently returns incorrect decrypted data. `tweak` is optional
  and defaults to `b''`.

> [!NOTE]
> **Note:** If `keyset` (for raw keysets), `data`, or `tweak` is `NULL`, the function returns `NULL`. If an argument to `KEYS.KEYSET_CHAIN` is `NULL`, `FPE_DECRYPT` returns an error, even when it's called with the `SAFE.` prefix.

**Return type**

`ARRAY<INT64>`

**Examples**

> [!NOTE]
> **Note:** These examples pass raw keysets, which are for testing only. In production, pass [`KEYS.KEYSET_CHAIN`](#keyskeyset_chain) directly as the first argument to `FPE_DECRYPT`. A UDF that takes a `keyset BYTES` parameter can't accept a wrapped keyset.

The following example creates a helper user-defined function
(`fpe_decrypt_string`) that decrypts strings over any custom `alphabet` and is
used by the format-specific examples that follow. Ensure `alphabet` contains
`radix` unique characters and that every character in `ciphertext` exists in
`alphabet`. Otherwise `STRPOS(alphabet, c) - 1` evaluates to `-1` and
`FPE_DECRYPT` returns an `Input element out of bounds` error:

```sql
-- Universal string decryption function (exact mathematical inverse)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
  keyset BYTES,
  ciphertext STRING,
  tweak BYTES,
  alphabet STRING
) RETURNS STRING AS ((
  -- Stage 3: Map each decrypted integer back to its character and join in order
  SELECT STRING_AGG(SPLIT(alphabet, '')[OFFSET(digit)], '' ORDER BY off)
  FROM UNNEST(
    -- Stage 2: Decrypt the 0-based integer array
    FPE_DECRYPT(
      keyset,
      -- Stage 1: Map ciphertext characters to 0-based alphabet indices
      (SELECT ARRAY_AGG(STRPOS(alphabet, c) - 1 ORDER BY off)
       FROM UNNEST(SPLIT(ciphertext, '')) AS c WITH OFFSET off),
      tweak
    )
  ) AS digit WITH OFFSET off
));
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that decrypts the middle
six digits of a `XXXX-XXXX-XXXX-XXXX` credit card number using a keyset with
`radix = 10` and `input_length = 6`, binding the visible BIN and last four
digits into the tweak:

```sql
-- Unmask function (decrypts middle 6 digits bound to visible BIN + last 4 digits)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_unmask_card_preserve_bin`(
  keyset BYTES, masked_card STRING, tweak BYTES
) RETURNS STRING AS (
  CONCAT(
    SUBSTR(masked_card, 1, 7),
    REGEXP_REPLACE(
      `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
        keyset,
        REPLACE(SUBSTR(masked_card, 8, 7), '-', ''),
        CONCAT(
          tweak,
          b':',
          CAST(CONCAT(SUBSTR(masked_card, 1, 4), SUBSTR(masked_card, 6, 2), SUBSTR(masked_card, 16, 4)) AS BYTES)
        ),
        '0123456789'
      ),
      r'^(\d{2})(\d{4})$',
      r'\1-\2'
    ),
    SUBSTR(masked_card, 15, 5)
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that decrypts US Social
Security Numbers (SSNs) in `XXX-XX-XXXX` format using a radix of `10`,
`input_length = 9`, and the 10-digit alphabet `'0123456789'`. It strips hyphens
before decryption and restores `XXX-XX-XXXX` formatting afterward:

```sql
-- Decrypt SSN (9 digits, restoring XXX-XX-XXXX format)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_decrypt_ssn`(
  keyset BYTES, cipher_ssn STRING, tweak BYTES
) RETURNS STRING AS (
  REGEXP_REPLACE(
    `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
      keyset, REPLACE(cipher_ssn, '-', ''), tweak, '0123456789'
    ),
    r'^(\d{3})(\d{2})(\d{4})$',
    r'\1-\2-\3'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that decrypts
alphanumeric customer IDs and tokens using a radix value of `62`
(case-sensitive) and an alphabet value of
`'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'`:

```sql
-- Decrypt customer ID
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_decrypt_customer_id`(
  keyset BYTES, cipher_id STRING, tweak BYTES
) RETURNS STRING AS (
  `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
    keyset, cipher_id, tweak,
    '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that decrypts Passenger
Name Records (PNRs) and Vehicle Identification Numbers (VINs) for flight and car
booking. The example uses a radix value of `36` (case-insensitive) and an
alphabet value of `'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'`. The function
returns decrypted values in uppercase:

```sql
-- Decrypt booking code
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_decrypt_pnr`(
  keyset BYTES, cipher_pnr STRING, tweak BYTES
) RETURNS STRING AS (
  `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
    keyset, UPPER(cipher_pnr), tweak, '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that decrypts
12-character hexadecimal tokens and MAC addresses using a radix value of `16`,
`input_length = 12`, and an alphabet value of `'0123456789abcdef'`. For
`XX:XX:XX:XX:XX:XX` MAC addresses, it strips colons before decryption and
restores them afterward. The function returns decrypted values in lowercase:

```sql
-- Decrypt 12-character hexadecimal tokens and MAC addresses
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_decrypt_hex`(
  keyset BYTES, cipher_hex STRING, tweak BYTES
) RETURNS STRING AS ((
  SELECT IF(
    REGEXP_CONTAINS(cipher_hex, r'^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$'),
    REGEXP_REPLACE(dec, r'^(.{2})(.{2})(.{2})(.{2})(.{2})(.{2})$', r'\1:\2:\3:\4:\5:\6'),
    dec
  )
  FROM (
    SELECT `PROJECT_ID.DATASET_ID.fpe_decrypt_string`(
      keyset, REPLACE(LOWER(cipher_hex), ':', ''), tweak, '0123456789abcdef'
    ) AS dec
  )
));
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

### `FPE_ENCRYPT`

```googlesql
FPE_ENCRYPT(keyset, data[, tweak])
FPE_ENCRYPT(KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset), data[, tweak])
```

**Description**

Encrypts data using the
[National Institute of Standards and Technology (NIST)](https://csrc.nist.gov/pubs/sp/800/38/g/upd1/final) FF1
Format-Preserving Encryption (FPE) algorithm. FPE is deterministic for a
given `keyset` and `tweak`. When values share the same keyset, tweak, and
format, you can perform `JOIN`, `GROUP BY`, and `COUNT(DISTINCT)` directly on
encrypted columns.

**Definitions**

- `keyset`: a serialized raw (cleartext) `BYTES` keyset returned by a `KEYS`
  function such as [`KEYS.NEW_KEYSET`](#keysnew_keyset),
  or a `STRUCT` returned directly by [`KEYS.KEYSET_CHAIN`](#keyskeyset_chain)
  for a wrapped keyset. The keyset contains a
  [Tink keyset](https://developers.google.com/tink/design/keysets) with an FF1 cryptographic key permanently
  configured for one `radix` and one `input_length` (you can't reuse a keyset
  across values with different lengths or radices).

  - A raw keyset contains unencrypted cryptographic key material directly in
    SQL. Use this option only for testing. You can generate a raw keyset by
    using the [`KEYS.NEW_KEYSET` function](#keysnew_keyset).

  - A wrapped keyset contains a Cloud KMS-wrapped key encrypted using
    [Cloud KMS envelope encryption](https://cloud.google.com/kms/docs/envelope-encryption). You can
    generate a wrapped keyset by using the
    [`KEYS.NEW_WRAPPED_KEYSET` function](#keysnew_wrapped_keyset). You can't pass a
    wrapped keyset directly as a `BYTES` `keyset`; you must pass it using the
    [`KEYS.KEYSET_CHAIN` function](#keyskeyset_chain).

  - The radix is the number of unique characters in the allowed alphabet. For
    example, the radix is `10` for decimal digits (0-9), and `62` for
    alphanumeric (0-9, A-Z, a-z) characters.

  - The input length is the fixed number of characters or digits per value. For
    example, the input length is `6` for the middle digits of a credit card or
    an airline booking code, and `9` for US Social Security numbers (SSNs).

- `data`: an `ARRAY<INT64>` that contains the data to encrypt. Each element must
  be an integer in the range `[0, radix - 1]`, and `ARRAY_LENGTH(data)` must
  match the `input_length` configured in `keyset`. If `data` contains a `NULL`
  element, contains an integer outside `[0, radix - 1]`, or has a length that
  doesn't match `input_length`, the function returns an error, or it returns
  `NULL` when it's called with the `SAFE.` prefix.

- `tweak`: a `BYTES` value that is contextually bound to data to provide
  cryptographic domain separation. Each unique keyset and tweak combination
  results in a unique ciphertext for a given input. `tweak` is optional and
  defaults to `b''`.

> [!NOTE]
> **Note:** If `keyset` (for raw keysets), `data`, or `tweak` is `NULL`, the function returns `NULL`. If an argument to `KEYS.KEYSET_CHAIN` is `NULL`, `FPE_ENCRYPT` returns an error, even when it's called with the `SAFE.` prefix.

**Return type**

`ARRAY<INT64>`

**Examples**

> [!NOTE]
> **Note:** These examples pass raw keysets, which are for testing only. In production, pass [`KEYS.KEYSET_CHAIN`](#keyskeyset_chain) directly as the first argument to `FPE_ENCRYPT`. A UDF that takes a `keyset BYTES` parameter can't accept a wrapped keyset.

The following example creates a helper user-defined function
(`fpe_encrypt_string`) that encrypts strings over any custom `alphabet` and is
used by the format-specific examples that follow. Ensure `alphabet` contains
`radix` unique characters and that every character in `plaintext` exists in
`alphabet`. Otherwise `STRPOS(alphabet, c) - 1` evaluates to `-1` and
`FPE_ENCRYPT` returns an `Input element out of bounds` error:

```sql
-- Universal string encryption function (alphabet length must equal keyset radix)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
  keyset BYTES,
  plaintext STRING,
  tweak BYTES,
  alphabet STRING
) RETURNS STRING AS ((
  -- Stage 3: Map each encrypted integer back to its character and join in order
  SELECT STRING_AGG(SPLIT(alphabet, '')[OFFSET(digit)], '' ORDER BY off)
  FROM UNNEST(
    -- Stage 2: Encrypt the 0-based integer array
    FPE_ENCRYPT(
      keyset,
      -- Stage 1: Map input string characters to 0-based alphabet indices
      (SELECT ARRAY_AGG(STRPOS(alphabet, c) - 1 ORDER BY off)
       FROM UNNEST(SPLIT(plaintext, '')) AS c WITH OFFSET off),
      tweak
    )
  ) AS digit WITH OFFSET off
));
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function for `XXXX-XXXX-XXXX-XXXX`
credit card numbers using a keyset with `radix = 10` and `input_length = 6`. It
preserves the first six digits (the Bank Identification Number), the last four
digits, and the hyphens while encrypting the middle six digits and binding the
visible digits into the tweak:

```sql
-- Mask function (encrypts middle 6 digits and binds visible BIN + last 4 digits into tweak)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_mask_card_preserve_bin`(
  keyset BYTES, raw_card STRING, tweak BYTES
) RETURNS STRING AS (
  CONCAT(
    SUBSTR(raw_card, 1, 7),
    REGEXP_REPLACE(
      `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
        keyset,
        REPLACE(SUBSTR(raw_card, 8, 7), '-', ''),
        CONCAT(
          tweak,
          b':',
          CAST(CONCAT(SUBSTR(raw_card, 1, 4), SUBSTR(raw_card, 6, 2), SUBSTR(raw_card, 16, 4)) AS BYTES)
        ),
        '0123456789'
      ),
      r'^(\d{2})(\d{4})$',
      r'\1-\2'
    ),
    SUBSTR(raw_card, 15, 5)
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that encrypts US Social
Security Numbers (SSNs) in `XXX-XX-XXXX` format using a radix of `10`,
`input_length = 9`, and the 10-digit alphabet `'0123456789'`. It strips hyphens
before encryption and restores `XXX-XX-XXXX` formatting afterward:

```sql
-- Encrypt SSN (9 digits, preserving XXX-XX-XXXX format)
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_encrypt_ssn`(
  keyset BYTES, ssn STRING, tweak BYTES
) RETURNS STRING AS (
  REGEXP_REPLACE(
    `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
      keyset, REPLACE(ssn, '-', ''), tweak, '0123456789'
    ),
    r'^(\d{3})(\d{2})(\d{4})$',
    r'\1-\2-\3'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that encrypts
alphanumeric customer IDs and tokens using a radix value of `62`
(case-sensitive) and an alphabet value of
`'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'`:

```sql
-- Encrypt alphanumeric customer ID
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_encrypt_customer_id`(
  keyset BYTES, id STRING, tweak BYTES
) RETURNS STRING AS (
  `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
    keyset, id, tweak,
    '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that encrypts Passenger
Name Records (PNRs) and Vehicle Identification Numbers (VINs) for flight and car
booking. The example uses a radix value of `36` (case-insensitive) and an
alphabet value of `'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'`. The function
converts input to uppercase before encrypting, so lowercase and uppercase
values produce the same ciphertext:

```sql
-- Encrypt booking PNRs and VINs
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_encrypt_pnr`(
  keyset BYTES, pnr_vin STRING, tweak BYTES
) RETURNS STRING AS (
  `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
    keyset, UPPER(pnr_vin), tweak,
    '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
  )
);
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

The following example creates a user-defined function that encrypts
12-character hexadecimal tokens and MAC addresses using a radix value of `16`,
`input_length = 12`, and an alphabet value of `'0123456789abcdef'`. For
`XX:XX:XX:XX:XX:XX` MAC addresses, it strips colons before encryption and
restores them afterward. The function converts input to lowercase before
encrypting, so uppercase and lowercase values produce the same ciphertext:

```sql
-- Encrypt 12-character hexadecimal tokens and MAC addresses
CREATE OR REPLACE FUNCTION `PROJECT_ID.DATASET_ID.fpe_encrypt_hex`(
  keyset BYTES, hex_str STRING, tweak BYTES
) RETURNS STRING AS ((
  SELECT IF(
    REGEXP_CONTAINS(hex_str, r'^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$'),
    REGEXP_REPLACE(enc, r'^(.{2})(.{2})(.{2})(.{2})(.{2})(.{2})$', r'\1:\2:\3:\4:\5:\6'),
    enc
  )
  FROM (
    SELECT `PROJECT_ID.DATASET_ID.fpe_encrypt_string`(
      keyset, REPLACE(LOWER(hex_str), ':', ''), tweak, '0123456789abcdef'
    ) AS enc
  )
));
```

Replace the following:

- `PROJECT_ID`: The project ID.
- `DATASET_ID`: The dataset ID.

### `KEYS.KEYSET_CHAIN`

```googlesql
KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset)
```

**Description**

Can be used in place of the `keyset` argument to the AEAD,
deterministic encryption, and FPE functions to pass a
[Tink](https://github.com/google/tink/blob/master/docs/KEY-MANAGEMENT.md) keyset that's encrypted with a
[Cloud KMS key](https://cloud.google.com/kms/docs/resource-hierarchy). This function lets you use
other encryption functions
without including plaintext keys in a query.

Pass `KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset)` directly as the
first argument to the encryption or decryption function without storing its
`STRUCT` output in a variable, CTE, subquery, table column, or UDF parameter.

This function takes the following arguments:

- `kms_resource_name`: A non-`NULL` `STRING` literal, query parameter, or
  script variable that
  contains the resource path to the Cloud KMS key used to decrypt
  `first_level_keyset`. This key must reside in the same Cloud region or
  multi-region where this function is executed (`global` isn't supported),
  and the caller must hold `roles/cloudkms.cryptoKeyDecrypterViaDelegation`
  (`cloudkms.cryptoKeyVersions.useToDecryptViaDelegation`). A
  Cloud KMS key looks like this:

  ```googlesql
  gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key
  ```
- `first_level_keyset`: A non-`NULL` constant `BYTES` expression or
  per-statement parameter (literal, `FROM_BASE64('...')` on a literal, query
  parameter, or script variable) that represents a
  [wrapped keyset](https://docs.cloud.google.com/bigquery/docs/aead-encryption-concepts#wrapped_keysets) returned by `KEYS.NEW_WRAPPED_KEYSET`,
  `KEYS.REWRAP_KEYSET`, or `KEYS.ROTATE_WRAPPED_KEYSET`.
  FPE keysets don't support rotation, so `KEYS.ROTATE_WRAPPED_KEYSET` applies
  only to AEAD and deterministic
  encryption keysets. Table columns, UDF parameters, raw
  keysets from `KEYS.NEW_KEYSET`, and nested `KEYS.NEW_WRAPPED_KEYSET(...)`
  calls aren't allowed.

**Return Data Type**

`STRUCT`

**Example**

This example creates a table of example data, then shows how to encrypt that
data using a wrapped (encrypted) keyset. Finally it shows how to query the
encrypted version of the data.

The following statement creates a table `RawCustomerData` containing a column of
customer ids and a column of favorite animals.

```googlesql
CREATE TABLE aead.RawCustomerData AS
SELECT
  1 AS customer_id,
  b'jaguar' AS favorite_animal
UNION ALL
SELECT
  2 AS customer_id,
  b'zebra' AS favorite_animal
UNION ALL
SELECT
  3 AS customer_id,
  b'zebra' AS favorite_animal;
```

The following statement creates a table `EncryptedCustomerData` containing a
column of unique IDs and a column of ciphertext. The statement encrypts the
plaintext `favorite_animal` using the first_level_keyset provided.

```googlesql
DECLARE kms_resource_name STRING;
DECLARE first_level_keyset BYTES;
SET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
SET first_level_keyset = b'\012\044\000\107\275\360\176\264\206\332\235\215\304...';

CREATE TABLE aead.EncryptedCustomerData AS
SELECT
  customer_id,
  AEAD.ENCRYPT(
    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),
    favorite_animal,
    CAST(CAST(customer_id AS STRING) AS BYTES)
  ) AS encrypted_animal
FROM
  aead.RawCustomerData;
```

The following query uses the first_level_keyset to decrypt data in the
`EncryptedCustomerData` table.

```googlesql
DECLARE kms_resource_name STRING;
DECLARE first_level_keyset BYTES;
SET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
SET first_level_keyset = b'\012\044\000\107\275\360\176\264\206\332\235\215\304...';

SELECT
  customer_id,
  AEAD.DECRYPT_BYTES(
    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),
    encrypted_animal,
    CAST(CAST(customer_id AS STRING) AS BYTES)
  ) AS favorite_animal
FROM
  aead.EncryptedCustomerData;
```

The previous two steps also work with the `DETERMINISTIC_ENCRYPT` and
`DETERMINISTIC_DECRYPT_BYTES` functions. The wrapped keyset must be created
using the `DETERMINISTIC_AEAD_AES_SIV_CMAC_256` type.

The following statement creates a table `EncryptedCustomerData` containing a
column of unique IDs and a column of ciphertext. The statement encrypts the
plaintext `favorite_animal` using the first_level_keyset provided. The
ciphertext is the same only when the keyset, the plaintext, and
`additional_data` are all identical. This example passes `customer_id` as
`additional_data`, so the ciphertexts for customers 2 and 3 differ although
their plaintext `favorite_animal` is the same.

Adapted (not in the official docs): the input table `daead.RawCustomerData`, which this page never creates, is changed to `aead.RawCustomerData`, the table created at the start of this example.

```googlesql
DECLARE kms_resource_name STRING;
DECLARE first_level_keyset BYTES;
SET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
SET first_level_keyset = b'\012\044\000\107\275\360\176\264\206\332\235\215\304...';

CREATE TABLE daead.EncryptedCustomerData AS
SELECT
  customer_id,
  DETERMINISTIC_ENCRYPT(
    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),
    favorite_animal,
    CAST(CAST(customer_id AS STRING) AS BYTES)
  ) AS encrypted_animal
FROM
  aead.RawCustomerData;
```

The following query uses the first_level_keyset to decrypt data in the
`EncryptedCustomerData` table.

```googlesql
DECLARE kms_resource_name STRING;
DECLARE first_level_keyset BYTES;
SET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
SET first_level_keyset = b'\012\044\000\107\275\360\176\264\206\332\235\215\304...';

SELECT
  customer_id,
  DETERMINISTIC_DECRYPT_BYTES(
    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),
    encrypted_animal,
    CAST(CAST(customer_id AS STRING) AS BYTES)
  ) AS favorite_animal
FROM daead.EncryptedCustomerData;
```

For `FPE_ENCRYPT` and `FPE_DECRYPT`, you must create the wrapped keyset using
the `FPE_FF1` key type. The following script creates a wrapped `FPE_FF1` keyset,
then encrypts and decrypts a nine-digit array. In production, persist
`wrapped_keyset` in a table rather than regenerating it on every run:

```googlesql
DECLARE kms_resource_name STRING DEFAULT 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
DECLARE wrapped_keyset BYTES;

SET wrapped_keyset = (
  SELECT KEYS.NEW_WRAPPED_KEYSET(
    kms_resource_name,
    'FPE_FF1',
    metadata => '{"radix": 10, "input_length": 9}'
  )
);

WITH EncryptedData AS (
  SELECT FPE_ENCRYPT(
    KEYS.KEYSET_CHAIN(kms_resource_name, wrapped_keyset),
    [1, 2, 3, 4, 5, 6, 7, 8, 9],
    b'context_tweak'
  ) AS encrypted_digits
)
SELECT
  encrypted_digits,
  FPE_DECRYPT(
    KEYS.KEYSET_CHAIN(kms_resource_name, wrapped_keyset),
    encrypted_digits,
    b'context_tweak'
  ) AS decrypted_digits
FROM EncryptedData;
```

### `KEYS.NEW_KEYSET`

```googlesql
KEYS.NEW_KEYSET(key_type[, metadata => metadata_value])
```

**Description**

Returns a serialized keyset containing a new key based on `key_type`. The
returned keyset is a serialized `BYTES`
representation of
[google.crypto.tink.Keyset](https://github.com/google/tink/blob/master/proto/tink.proto)
that contains a primary cryptographic key and no additional keys. You can use
the keyset with the `AEAD.ENCRYPT`, `AEAD.DECRYPT_BYTES`, and
`AEAD.DECRYPT_STRING` functions, or with the
`FPE_ENCRYPT` and `FPE_DECRYPT` functions, for encryption and
decryption, as well as with the `KEYS` group of key- and keyset-related
functions (except `KEYS.ROTATE_KEYSET` and
`KEYS.ADD_KEY_FROM_RAW_BYTES`, which don't support `FPE_FF1`).

This function takes the following arguments:

- `key_type`: A `STRING` literal, query parameter, or script variable
  that represents the type of key to create. `key_type` can't be a `NULL`
  literal. If a query parameter or script variable is `NULL`, the function
  returns `NULL`. `key_type` can be:

  - `AEAD_AES_GCM_256`: Creates a 256-bit key with the pseudo-random number
    generator provided by [boringSSL](https://boringssl.googlesource.com/boringssl/). The key uses AES-GCM for
    encryption and decryption operations.

  - `DETERMINISTIC_AEAD_AES_SIV_CMAC_256`:
    Creates a 512-bit `AES-SIV-CMAC` key, which contains a 256-bit `AES-CTR`
    key and 256-bit `AES-CMAC` key. The `AES-SIV-CMAC` key is created with
    the pseudo-random number generator provided by [boringSSL](https://boringssl.googlesource.com/boringssl/).
    The key uses AES-SIV for encryption and decryption operations.

  - `FPE_FF1`:
    Creates a Format-Preserving Encryption (FPE) key using the FF1 algorithm
    (NIST SP 800-38G). The key uses FF1 for encryption and decryption
    operations. If you specify `FPE_FF1`, you must also provide the
    `metadata` argument.

- `metadata`: A named argument that takes a `STRING` expression. This argument
  is required when `key_type` is `FPE_FF1` and isn't supported for other key
  types. When `key_type` is `FPE_FF1`, if `metadata` is `NULL`, the function
  returns `NULL`. The string must
  be a JSON object containing only
  the integer fields `"radix"` (the size of the character alphabet) and
  `"input_length"` (the exact length of the plaintext or ciphertext array),
  such as `'{"radix": 10, "input_length": 9}'`. `radix` must be in `[2, 65536]`,
  `input_length` must be at least `2`, the total domain must satisfy the NIST SP
  800-38G minimum `POW(radix, input_length) >= 1,000,000`, and each half of the
  input must encode at most 64 bits
  (`CEIL(input_length / 2) * LOG(radix, 2) <= 64`, up to 128 bits total). For
  numeric digits (`radix = 10`), `input_length` must be in `[6, 38]`; for
  hexadecimal (`radix = 16`), `[5, 32]`; and for alphanumeric strings
  (`radix = 62`), `[4, 20]`.

**Return Data Type**

`BYTES`

**Example**

The following query creates a keyset for each row in `CustomerIds`, which can
subsequently be used to encrypt data. Each keyset contains a single encryption
key with randomly-generated key data. Each row in the output contains a
`customer_id` and an `'AEAD_AES_GCM_256'` key in
`BYTES`.

```googlesql
SELECT customer_id, KEYS.NEW_KEYSET('AEAD_AES_GCM_256') AS keyset
FROM (
  SELECT 1 AS customer_id UNION ALL
  SELECT 2 UNION ALL
  SELECT 3
) AS CustomerIds;
```

The following query creates a raw test keyset for each row in `CustomerIds`
using the `FPE_FF1` key type (use raw keysets for non-production testing only):

```googlesql
SELECT customer_id, KEYS.NEW_KEYSET('FPE_FF1', metadata => '{"radix": 10, "input_length": 9}') AS keyset
FROM (
  SELECT 1 AS customer_id UNION ALL
  SELECT 2 UNION ALL
  SELECT 3
) AS CustomerIds;
```

### `KEYS.NEW_WRAPPED_KEYSET`

```googlesql
KEYS.NEW_WRAPPED_KEYSET(kms_resource_name, key_type[, metadata => metadata_value])
```

**Description**

Creates a new keyset and encrypts it with a
[Cloud KMS key](https://cloud.google.com/kms/docs/resource-hierarchy).
Returns the [wrapped keyset](https://docs.cloud.google.com/bigquery/docs/aead-encryption-concepts#wrapped_keysets) as a `BYTES`
representation of [google.crypto.tink.Keyset](https://github.com/google/tink/blob/master/proto/tink.proto)
that contains a primary cryptographic key and no additional keys.

This function takes the following arguments:

- `kms_resource_name`: A non-`NULL` constant `STRING` expression, query
  parameter, or script variable that contains the resource path to the
  Cloud KMS key. The Cloud KMS key must reside in the same
  Cloud region or multi-region where this function is executed (`global` isn't
  supported), and the caller must hold
  `roles/cloudkms.cryptoKeyEncrypterViaDelegation`
  (`cloudkms.cryptoKeyVersions.useToEncryptViaDelegation`). A
  Cloud KMS key looks like this:

  ```googlesql
  gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key
  ```
- `key_type`: A non-`NULL` `STRING` literal, query parameter, or script
  variable representing the keyset type. `key_type` can be one of the
  following values:

  - `AEAD_AES_GCM_256`: Creates a 256-bit key with the pseudo-random number
    generator provided by [boringSSL](https://boringssl.googlesource.com/boringssl/). The key uses AES-GCM for
    encryption and decryption operations.

  - `DETERMINISTIC_AEAD_AES_SIV_CMAC_256`:
    Creates a 512-bit `AES-SIV-CMAC` key, which contains a 256-bit `AES-CTR` key
    and 256-bit `AES-CMAC` key. The `AES-SIV-CMAC` key is created with the
    pseudo-random number generator provided by [boringSSL](https://boringssl.googlesource.com/boringssl/). The key
    uses AES-SIV for encryption and decryption operations.

  - `FPE_FF1`:
    Creates a Format-Preserving Encryption (FPE) key using the FF1 algorithm
    (NIST SP 800-38G). The key uses FF1 for encryption and decryption
    operations. If you specify `FPE_FF1`, you must also provide the `metadata`
    argument.

- `metadata`: A named argument that takes a non-`NULL` constant `STRING`
  expression, query parameter, or script variable. This argument is required
  when `key_type` is `FPE_FF1` and isn't supported for other key types. The
  string must be a JSON object containing
  only the integer fields `"radix"` (the size of the character alphabet) and
  `"input_length"` (the exact length of the plaintext or ciphertext array),
  such as `'{"radix": 10, "input_length": 9}'`. `radix` must be in `[2, 65536]`,
  `input_length` must be at least `2`, the total domain must satisfy the NIST SP
  800-38G minimum `POW(radix, input_length) >= 1,000,000`, and each half of the
  input must encode at most 64 bits
  (`CEIL(input_length / 2) * LOG(radix, 2) <= 64`, up to 128 bits total). For
  numeric digits (`radix = 10`), `input_length` must be in `[6, 38]`; for
  hexadecimal (`radix = 16`), `[5, 32]`; and for alphanumeric strings
  (`radix = 62`), `[4, 20]`.

**Return Data Type**

`BYTES`

**Example**

Put the following variables above each example query that you run:

```googlesql
DECLARE kms_resource_name STRING DEFAULT 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';
```

The following query creates a wrapped keyset, which contains the ciphertext
produced by encrypting a [Tink](https://github.com/google/tink/blob/master/proto/tink.proto) keyset
with the specified Cloud KMS key. If you run the query multiple times,
it generates multiple wrapped keysets, and each wrapped keyset is unique to
each query that's run.

```googlesql
SELECT KEYS.NEW_WRAPPED_KEYSET(kms_resource_name, 'AEAD_AES_GCM_256');
```

The following query creates a wrapped `FPE_FF1` keyset configured for 9 decimal
digits (`radix = 10`, `input_length = 9`). When assigning the output to a script
variable, wrap `KEYS.NEW_WRAPPED_KEYSET` in a scalar `SELECT` subquery:

```googlesql
DECLARE wrapped_keyset BYTES;

SET wrapped_keyset = (
  SELECT KEYS.NEW_WRAPPED_KEYSET(
    kms_resource_name,
    'FPE_FF1',
    metadata => '{"radix": 10, "input_length": 9}'
  )
);
```

Multiple calls to this function with the same arguments in one query
return the same value. For example, the following query only creates one
wrapped keyset and returns it for each row in a table called `my_table` (to
create multiple distinct keysets with identical arguments, run separate SQL
statements).

```googlesql
SELECT
  *,
  KEYS.NEW_WRAPPED_KEYSET(kms_resource_name, 'AEAD_AES_GCM_256')
FROM my_table;
```

## Notes

- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/fpe_functions (Markdown twin and rendered page fetched 2026-12-24).
- Converted mechanically from the official Markdown twin: headings are one level lower than on the page; and the text of each code block is taken from the rendered page, because the twin shortens the dashes in result-table borders. The other changes to the text and the code examples, beyond this conversion, are listed in the Notes below.
- Links to other pages of this reference point to the local files when the target heading exists here; all other links point to the official docs.
- Corrected from the official docs: the text before the `daead.EncryptedCustomerData` example says the ciphertext is the same for customers 2 and 3 because their plaintext is the same. The example passes each row's `customer_id` as `additional_data`, which is bound to the ciphertext, and customers 2 and 3 have different IDs, so their ciphertexts differ; the sentence is changed accordingly.
- Corrected from the official docs: the `DETERMINISTIC_ENCRYPT` example reads `daead.RawCustomerData`, which no step on this page creates; the input is changed to `aead.RawCustomerData`, the table that the first statement of this example creates.

## Related

- [Index of this directory](./README.md)
