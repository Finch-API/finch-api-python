# Changelog

## [2.11.0](https://github.com/Finch-API/finch-api-python/compare/v2.10.0...v2.11.0) (2026-12-17)


### Features

* **benefits:** don't reuse an unenroll task when the stop date changes - DDR-1360 ([6ad7616](https://github.com/Finch-API/finch-api-python/commit/6ad76166e378b29bd915c46010a61094a8a95e78))

## [2.10.0](https://github.com/Finch-API/finch-api-python/compare/v2.9.2...v2.10.0) (2026-12-11)


### Features

* **benefit-plan-admin:** accept coverage date, individual and plan filters on the list endpoints [DDR-1177] ([4ba8118](https://github.com/Finch-API/finch-api-python/commit/4ba81184c685cf72aaf2f7f84edb255dfb455899))
* **benefits:** report pending employer approval on Paycom deduction jobs ([e5699ea](https://github.com/Finch-API/finch-api-python/commit/e5699ea33f7a9a0efd37c93a82951700f5c66508))
* **benefits:** return 422 when no payroll codes are mapped on benefits read [DDR-1016] ([f84c5f9](https://github.com/Finch-API/finch-api-python/commit/f84c5f9f1c0485c0523cf8a6f272820798dfc967))
* **manual_task:** expose sla_deadline on GET /jobs/manual/{job_id} [DDR-705] ([a1adbd5](https://github.com/Finch-API/finch-api-python/commit/a1adbd580480f36a303d51ec0fd56b01649390a1))


### Bug Fixes

* **connect:** only auto-pick auth methods enabled for the application - DDR-1232 ([4d2da57](https://github.com/Finch-API/finch-api-python/commit/4d2da574dbf4ff0e78b9fd995e795dcc0cea65fd))
* **connect:** treat allow_multi_account_connections as always true ([a7e48e1](https://github.com/Finch-API/finch-api-python/commit/a7e48e1a21e7a730122e82a7e4b4c9c7439f63f2))


### Chores

* **codeowners:** DEVOPS-390 Transfer SDK ownership to Data Delivery ([#3](https://github.com/Finch-API/finch-api-python/issues/3)) ([6f6f8cf](https://github.com/Finch-API/finch-api-python/commit/6f6f8cfb4056617486a134df263a43d69a944d40))
* **codeowners:** DEVOPS-390 Transfer SDK ownership to Data Delivery ([#728](https://github.com/Finch-API/finch-api-python/issues/728)) ([5938d8a](https://github.com/Finch-API/finch-api-python/commit/5938d8a024f74fbbf802d3ad85db38a500d58aaf))
* **codeowners:** transfer ownership to data delivery ([5938d8a](https://github.com/Finch-API/finch-api-python/commit/5938d8a024f74fbbf802d3ad85db38a500d58aaf))
* **codeowners:** transfer ownership to data delivery ([6f6f8cf](https://github.com/Finch-API/finch-api-python/commit/6f6f8cfb4056617486a134df263a43d69a944d40))


### Documentation

* **ben-admin:** publish dependent coverage start_date, end_date and status [DDR-1297] ([cf63cce](https://github.com/Finch-API/finch-api-python/commit/cf63cce80df5e536244a4f133153e89091064555))
* pending employer approval on the manual job ([5905340](https://github.com/Finch-API/finch-api-python/commit/5905340de61b8601ee9ce97c08f5b298fd9d4f09))
* **spec:** document entity_ids on job-status, forward and sandbox endpoints [DDR-1244] ([cdc24f4](https://github.com/Finch-API/finch-api-python/commit/cdc24f424fbdfe19062fa3d845b080e2650977bb))

## [2.9.2](https://github.com/Finch-API/finch-api-python/compare/v2.9.1...v2.9.2) (2026-10-30)


### Documentation

* **spec:** fix OpenAPI lint errors flagged by Unum's Spectral review [DDR-984] ([68113a0](https://github.com/Finch-API/finch-api-python/commit/68113a01e87a6dad5f442b6524a053e7808c79fe))

## [2.9.1](https://github.com/Finch-API/finch-api-python/compare/v2.9.0...v2.9.1) (2026-10-22)


### Documentation

* **spec:** clarify redirect_uri requirement on connect and token endpoints [DDR-1050] ([3eca067](https://github.com/Finch-API/finch-api-python/commit/3eca067f301fa924c977fe7e6b49233906e3ac44))
* **spec:** document missing entity_ids error for multi-entity connections [DDR-1051] ([b66faa8](https://github.com/Finch-API/finch-api-python/commit/b66faa896620ec693a3aef28a01decd90b402b13))

## [2.9.0](https://github.com/Finch-API/finch-api-python/compare/v2.8.3...v2.9.0) (2026-10-13)


### Features

* **employment:** expose benefit_eligibility_class on the API surface [INT-4092] ([5ba11aa](https://github.com/Finch-API/finch-api-python/commit/5ba11aaeedc40af417d60457813fa971ae439197))

## [2.8.3](https://github.com/Finch-API/finch-api-python/compare/v2.8.2...v2.8.3) (2026-10-01)


### Documentation

* **spec:** document phone number format on individual phone_numbers ([12b021a](https://github.com/Finch-API/finch-api-python/commit/12b021a793353f6e48ff720ed4afb2ec114b8824))

## [2.8.2](https://github.com/Finch-API/finch-api-python/compare/v2.8.1...v2.8.2) (2026-09-15)


### Bug Fixes

* **sdk:** restore basic authentication for providers ([5362a49](https://github.com/Finch-API/finch-api-python/commit/5362a492d390299f6c635d40b10dc6c3b7459dbc))

## [2.8.1](https://github.com/Finch-API/finch-api-python/compare/v2.8.0...v2.8.1) (2026-08-21)


### Bug Fixes

* **stainless:** prevent codegen release deadlock - PLAT-3989 ([aa31c82](https://github.com/Finch-API/finch-api-python/commit/aa31c82479e92c18ed623da689c444b4742a88d2))

## [2.8.0](https://github.com/Finch-API/finch-api-python/compare/v2.7.0...v2.8.0) (2026-08-20)


### Features

* **stainless:** migrate SDK generation from Stainless SaaS to self-hosted stlc - PLAT-3989 ([3d8d408](https://github.com/Finch-API/finch-api-python/commit/3d8d408b18d9b1718afdc942bf8bc63151e6898d))

## 2.7.0 (2026-08-07)

Full Changelog: [v2.6.0...v2.7.0](https://github.com/Finch-API/finch-api-python/compare/v2.6.0...v2.7.0)

### Features

* **api:** api update ([ddc420c](https://github.com/Finch-API/finch-api-python/commit/ddc420c27d5b54d5763662065f330ae568283cc5))

## 2.6.0 (2026-08-07)

Full Changelog: [v2.5.1...v2.6.0](https://github.com/Finch-API/finch-api-python/compare/v2.5.1...v2.6.0)

### Features

* **api:** api update ([e280040](https://github.com/Finch-API/finch-api-python/commit/e280040979bfc139c7dec7df7f4578d0398f067c))

## 2.5.1 (2026-08-05)

Full Changelog: [v2.5.0...v2.5.1](https://github.com/Finch-API/finch-api-python/compare/v2.5.0...v2.5.1)

## 2.5.0 (2026-07-29)

Full Changelog: [v2.4.0...v2.5.0](https://github.com/Finch-API/finch-api-python/compare/v2.4.0...v2.5.0)

### Features

* **api:** api update ([ef65e2e](https://github.com/Finch-API/finch-api-python/commit/ef65e2e3a0d9e05b2e5a09855dc1af3a4dd9ccc4))

## 2.4.0 (2026-07-17)

Full Changelog: [v2.3.0...v2.4.0](https://github.com/Finch-API/finch-api-python/compare/v2.3.0...v2.4.0)

### Features

* **api:** api update ([f616b88](https://github.com/Finch-API/finch-api-python/commit/f616b8826871f77486b927b29ed76839bb519a17))
* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([8848074](https://github.com/Finch-API/finch-api-python/commit/88480743771a3345f4a7f95f2cae55978d9ec37e))

## 2.3.0 (2026-07-15)

Full Changelog: [v2.2.0...v2.3.0](https://github.com/Finch-API/finch-api-python/compare/v2.2.0...v2.3.0)

### Features

* **api:** api update ([0ce8204](https://github.com/Finch-API/finch-api-python/commit/0ce82044eb0ab15456c6e0f5a920c43db35802e8))

## 2.2.0 (2026-07-13)

Full Changelog: [v2.1.0...v2.2.0](https://github.com/Finch-API/finch-api-python/compare/v2.1.0...v2.2.0)

### Features

* **api:** api update ([2e8eab2](https://github.com/Finch-API/finch-api-python/commit/2e8eab2ee284482e6ed1070156bb378570cbc194))

## 2.1.0 (2026-07-01)

Full Changelog: [v2.0.0...v2.1.0](https://github.com/Finch-API/finch-api-python/compare/v2.0.0...v2.1.0)

### Features

* **api:** api update ([cd40e57](https://github.com/Finch-API/finch-api-python/commit/cd40e57ab21198dd2bba3c97711c30d8adf30fe4))

## 2.0.0 (2026-06-22)

Full Changelog: [v1.46.0...v2.0.0](https://github.com/Finch-API/finch-api-python/compare/v1.46.0...v2.0.0)

### Bug Fixes

* **payroll:** pay_statement_item is now a direct subresource of hris instead of company ([f8194d7](https://github.com/Finch-API/finch-api-python/commit/f8194d748c7b37fa624a3ca36f0f29b6243aa7d5))

## 1.46.0 (2026-06-22)

Full Changelog: [v1.45.0...v1.46.0](https://github.com/Finch-API/finch-api-python/compare/v1.45.0...v1.46.0)

### Features

* **api:** manual updates ([07e5096](https://github.com/Finch-API/finch-api-python/commit/07e5096d5de07067ccaf6e714c00e38acca319ec))

## 1.45.0 (2026-06-17)

Full Changelog: [v1.44.1...v1.45.0](https://github.com/Finch-API/finch-api-python/compare/v1.44.1...v1.45.0)

### Features

* **api:** add per endpoint security ([686b27e](https://github.com/Finch-API/finch-api-python/commit/686b27e6d19cc5858b420e2b1bb265f50791c7ea))
* **api:** add register benefits method ([d7caac4](https://github.com/Finch-API/finch-api-python/commit/d7caac40edd435141d67d2033a60719d6867e8dc))
* **api:** api update ([ccc3835](https://github.com/Finch-API/finch-api-python/commit/ccc38350f0a4076f2349962ca80aa52c47346dac))
* **api:** api update ([581ee7c](https://github.com/Finch-API/finch-api-python/commit/581ee7c9372b4eb5dd5858a0aa32bed0edb3a470))
* **api:** api update ([abb9fa0](https://github.com/Finch-API/finch-api-python/commit/abb9fa0f5555143e8dfcd483e859d4a2a6d5c9c0))
* **api:** api update ([0608eea](https://github.com/Finch-API/finch-api-python/commit/0608eea99892801e0575da4731a5717a3360be4b))
* **api:** api update ([c4bd9ea](https://github.com/Finch-API/finch-api-python/commit/c4bd9ea002acfc7aec3f1413d97f71040000e0c9))
* **api:** api update ([0a947a8](https://github.com/Finch-API/finch-api-python/commit/0a947a818fb4b1ccfe17cf7ee7a21b6d3c9d1bcc))
* **api:** api update ([9736c48](https://github.com/Finch-API/finch-api-python/commit/9736c482b0e58023b806d55096a7d271395efdbb))
* **api:** api update ([c6631fc](https://github.com/Finch-API/finch-api-python/commit/c6631fc8d74f89931be556746c6ce67e4cb62867))
* **api:** manual updates ([7708a43](https://github.com/Finch-API/finch-api-python/commit/7708a432267ae51d4ec98f21747c7fa5d7364b8c))
* **client:** add custom JSON encoder for extended type support ([02cb5a0](https://github.com/Finch-API/finch-api-python/commit/02cb5a0bdcdbd8b4652937928ca7d0b336f6c53c))
* **internal/types:** support eagerly validating pydantic iterators ([04753d4](https://github.com/Finch-API/finch-api-python/commit/04753d43634c69c6928d230c5c60c4846de1d536))
* **internal:** implement indices array format for query and form serialization ([a8f9575](https://github.com/Finch-API/finch-api-python/commit/a8f9575597da48d407feac3c4d13d592b4241192))
* support setting headers via env ([e3efcee](https://github.com/Finch-API/finch-api-python/commit/e3efceee56e129cc009ba0124341b49ad808f283))


### Bug Fixes

* **aliases:** resolve broken types for alias methods with pagination ([f22aab4](https://github.com/Finch-API/finch-api-python/commit/f22aab4df6b44baaf33724a64c18351a8902a58f))
* **api:** remove invalid transform config ([565de84](https://github.com/Finch-API/finch-api-python/commit/565de8480f61bf07d5dbd0fb39fbb8b4f5ea9671))
* **auth:** prioritize first auth header ([7946837](https://github.com/Finch-API/finch-api-python/commit/79468370cad93a682716afaa40d68e9c76994ff8))
* **client:** add missing f-string prefix in file type error message ([99e028e](https://github.com/Finch-API/finch-api-python/commit/99e028ee64f045980b7245948adc86b02ffeb63f))
* **client:** preserve hardcoded query params when merging with user params ([e9413d1](https://github.com/Finch-API/finch-api-python/commit/e9413d1d2f5684edd21808cb199e7b4cae9375f6))
* **deps:** bump minimum typing-extensions version ([16af387](https://github.com/Finch-API/finch-api-python/commit/16af387fd95f0207db3ce4a072cab0946ce977af))
* **docs:** fix mcp installation instructions for remote servers ([298ddec](https://github.com/Finch-API/finch-api-python/commit/298ddec8fded9a72146800253d644cb96227cbde))
* ensure file data are only sent as 1 parameter ([028a805](https://github.com/Finch-API/finch-api-python/commit/028a8051485aa5ef15c6f894ac20f11ba588211c))
* **pydantic:** do not pass `by_alias` unless set ([399bc94](https://github.com/Finch-API/finch-api-python/commit/399bc94cf48e0518f87b239ead5e869d66b03fce))
* sanitize endpoint path params ([896338f](https://github.com/Finch-API/finch-api-python/commit/896338f100cb035ad2ff29d9c7f199836aafe85c))
* **tests:** skip broken date validation test ([e22eb0f](https://github.com/Finch-API/finch-api-python/commit/e22eb0ffed3e42143600c931f2ab5b342160230c))
* use correct field name format for multipart file arrays ([f952a4d](https://github.com/Finch-API/finch-api-python/commit/f952a4d765d4295cbc6474787fa67b9dfa1fd19f))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([4c5544c](https://github.com/Finch-API/finch-api-python/commit/4c5544ca2e32e65798b720cd89f9f3a3b5c8cbc7))


### Chores

* **auth:** remove custom header handling code ([#692](https://github.com/Finch-API/finch-api-python/issues/692)) ([d64958b](https://github.com/Finch-API/finch-api-python/commit/d64958b1d3fb1ffbc25ea0d7785b838198b2fbff))
* **ci:** skip lint on metadata-only changes ([2f97b57](https://github.com/Finch-API/finch-api-python/commit/2f97b57c54b536e47a0117d22ecbe1330532028b))
* **ci:** skip uploading artifacts on stainless-internal branches ([0d13335](https://github.com/Finch-API/finch-api-python/commit/0d13335d29a546c8cc94e67b59c19835821f974e))
* **ci:** upgrade `actions/github-script` ([f342729](https://github.com/Finch-API/finch-api-python/commit/f3427295a99f7aa4a45412f699ec6b3cc41b16c2))
* format all `api.md` files ([8555964](https://github.com/Finch-API/finch-api-python/commit/8555964275d168e400ef190422baee5a1983eeb1))
* **internal:** add request options to SSE classes ([977dcfa](https://github.com/Finch-API/finch-api-python/commit/977dcfa5e7da78f0d4b465843e52a4fd2999799b))
* **internal:** bump dependencies ([0b67a64](https://github.com/Finch-API/finch-api-python/commit/0b67a64b36f6824c1000d126e5ed707e495c3c59))
* **internal:** codegen related update ([94aae5c](https://github.com/Finch-API/finch-api-python/commit/94aae5c36d464596cda9c899f64be67959fd9cb5))
* **internal:** codegen related update ([b746d12](https://github.com/Finch-API/finch-api-python/commit/b746d12f98b1fcb287bf1b7844fc8a2d864a7d86))
* **internal:** fix lint error on Python 3.14 ([b0f5ba3](https://github.com/Finch-API/finch-api-python/commit/b0f5ba3c117a989524c31e6c62ab9215f98fccd2))
* **internal:** make `test_proxy_environment_variables` more resilient ([e33584f](https://github.com/Finch-API/finch-api-python/commit/e33584fc7bc4aaaa73377f8436f9858190266236))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([9f092c7](https://github.com/Finch-API/finch-api-python/commit/9f092c7d989fbe863c8d8624238694c564a871f0))
* **internal:** more robust bootstrap script ([524ba9e](https://github.com/Finch-API/finch-api-python/commit/524ba9ee8dacdeb0cb810b409d9de754df330202))
* **internal:** reformat pyproject.toml ([d713cd0](https://github.com/Finch-API/finch-api-python/commit/d713cd0cebe21fbeea5e46f075c3bd7eb9f4fbe0))
* **internal:** tweak CI branches ([9e540f1](https://github.com/Finch-API/finch-api-python/commit/9e540f1c1e03cd4099b4b7338fc689c569bd8e54))
* **internal:** update gitignore ([fd09507](https://github.com/Finch-API/finch-api-python/commit/fd09507b7fce652401ad9b70288ecd584810a91c))
* **tests:** bump steady to v0.19.4 ([bfdc74c](https://github.com/Finch-API/finch-api-python/commit/bfdc74c110317db9f811a74dffe77401972f2886))
* **tests:** bump steady to v0.19.5 ([2822044](https://github.com/Finch-API/finch-api-python/commit/2822044db38b48467ff6d82e060071833d2a4940))
* **tests:** bump steady to v0.19.6 ([b3457c1](https://github.com/Finch-API/finch-api-python/commit/b3457c13fc3dcbe72cfb4adba20f064785e54e1e))
* **tests:** bump steady to v0.19.7 ([634c5ef](https://github.com/Finch-API/finch-api-python/commit/634c5ef26def74ca00f796e01cdd1412e10e7f82))
* **tests:** bump steady to v0.20.1 ([f92438d](https://github.com/Finch-API/finch-api-python/commit/f92438d4a64c8b830068bed2ee9b6ec45a3d9562))
* **tests:** bump steady to v0.20.2 ([2abc18d](https://github.com/Finch-API/finch-api-python/commit/2abc18d84f6101550cf5d898cf5d5492f00e08fa))
* **tests:** bump steady to v0.22.1 ([78e1421](https://github.com/Finch-API/finch-api-python/commit/78e14212421f1cb9ad536fb94b4f3992800d5cee))
* update mock server docs ([7891a91](https://github.com/Finch-API/finch-api-python/commit/7891a91c042ae55b9aeaec5980b81197b8692039))


### Refactors

* **tests:** switch from prism to steady ([8ff1f27](https://github.com/Finch-API/finch-api-python/commit/8ff1f27fe2442bfdc34937c1595fd23d2db9a60d))

## 1.44.1 (2026-01-16)

Full Changelog: [v1.44.0...v1.44.1](https://github.com/Finch-API/finch-api-python/compare/v1.44.0...v1.44.1)

### Chores

* **internal:** update `actions/checkout` version ([8b19e59](https://github.com/Finch-API/finch-api-python/commit/8b19e592256042a0e5e3daf597bfa29ebfdfa1c8))

## 1.44.0 (2026-01-13)

Full Changelog: [v1.43.0...v1.44.0](https://github.com/Finch-API/finch-api-python/compare/v1.43.0...v1.44.0)

### Features

* **api:** api update ([004c50f](https://github.com/Finch-API/finch-api-python/commit/004c50fd1518ea7bbab70bf275aa86cc9556b2ab))
* **client:** add support for binary request streaming ([c5fde16](https://github.com/Finch-API/finch-api-python/commit/c5fde16f5560a89e53f94ac444f86537c3946f73))


### Bug Fixes

* **client:** loosen auth header validation ([61fb929](https://github.com/Finch-API/finch-api-python/commit/61fb929e1cfc7f7c055f13a1c12c9590cb428594))

## 1.43.0 (2026-01-05)

Full Changelog: [v1.42.3...v1.43.0](https://github.com/Finch-API/finch-api-python/compare/v1.42.3...v1.43.0)

### Features

* **api:** api update ([72885ba](https://github.com/Finch-API/finch-api-python/commit/72885ba284dd6f36f99d4876daf3ea8a5467d7ce))


### Chores

* **internal:** codegen related update ([4d51ed5](https://github.com/Finch-API/finch-api-python/commit/4d51ed5b72e04d0dac4cc39525ca37377ad5b666))


### Documentation

* prominently feature MCP server setup in root SDK readmes ([ca943e8](https://github.com/Finch-API/finch-api-python/commit/ca943e890bdda91757ed54f6a527bdeb05bcc243))

## 1.42.3 (2025-12-19)

Full Changelog: [v1.42.2...v1.42.3](https://github.com/Finch-API/finch-api-python/compare/v1.42.2...v1.42.3)

### Chores

* **internal:** add `--fix` argument to lint script ([3ae3b64](https://github.com/Finch-API/finch-api-python/commit/3ae3b64ba8111d8fef71acb6ab1cf61da2b542b5))

## 1.42.2 (2025-12-17)

Full Changelog: [v1.42.1...v1.42.2](https://github.com/Finch-API/finch-api-python/compare/v1.42.1...v1.42.2)

### Bug Fixes

* use async_to_httpx_files in patch method ([4a91924](https://github.com/Finch-API/finch-api-python/commit/4a91924e1a39f14de1f91f01e3d1c4c86d30e9d0))


### Chores

* add missing docstrings ([0e4c89b](https://github.com/Finch-API/finch-api-python/commit/0e4c89bc8bb32e44f0bdfbf3c3d349c5d33c033d))
* **internal:** add missing files argument to base client ([ff3e0f5](https://github.com/Finch-API/finch-api-python/commit/ff3e0f57959407b4cd0ee2263db1d945acfb6178))

## 1.42.1 (2025-12-08)

Full Changelog: [v1.42.0...v1.42.1](https://github.com/Finch-API/finch-api-python/compare/v1.42.0...v1.42.1)

### Bug Fixes

* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([1a8a50a](https://github.com/Finch-API/finch-api-python/commit/1a8a50ab8b4a8398d00be2659827de0191067fbb))

## 1.42.0 (2025-12-02)

Full Changelog: [v1.41.2...v1.42.0](https://github.com/Finch-API/finch-api-python/compare/v1.41.2...v1.42.0)

### Features

* **api:** api update ([f730687](https://github.com/Finch-API/finch-api-python/commit/f7306871020ec264ad289455f31b942d0251809e))
* **api:** manual updates ([a00107b](https://github.com/Finch-API/finch-api-python/commit/a00107bb227b9dfa7daa3858fb06063d5b053e68))


### Bug Fixes

* ensure streams are always closed ([3b90188](https://github.com/Finch-API/finch-api-python/commit/3b90188ae6b7c3029cdd649d96ce4a07418584e2))
* **java:** Resolve name collisions ([b43172b](https://github.com/Finch-API/finch-api-python/commit/b43172be04510b5a760a1446d3b302e9487cf3ab))


### Chores

* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([f37f836](https://github.com/Finch-API/finch-api-python/commit/f37f836bfcafc6eca093e2158eaaf874350f52ee))
* update lockfile ([2b0384b](https://github.com/Finch-API/finch-api-python/commit/2b0384bce698659f8349abaa89c4c72fecc83b68))

## 1.41.2 (2025-11-21)

Full Changelog: [v1.41.1...v1.41.2](https://github.com/Finch-API/finch-api-python/compare/v1.41.1...v1.41.2)

### Chores

* add Python 3.14 classifier and testing ([6fd7abd](https://github.com/Finch-API/finch-api-python/commit/6fd7abdab86b3c8572605a278c793189b11cb5fd))

## 1.41.1 (2025-11-11)

Full Changelog: [v1.41.0...v1.41.1](https://github.com/Finch-API/finch-api-python/compare/v1.41.0...v1.41.1)

### Bug Fixes

* compat with Python 3.14 ([f4fd112](https://github.com/Finch-API/finch-api-python/commit/f4fd112653743b2c8b3b69a3d743afac56795f66))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([089dfda](https://github.com/Finch-API/finch-api-python/commit/089dfda7f9f34b736c6f3647c23a035da644d785))


### Chores

* **package:** drop Python 3.8 support ([17b56ad](https://github.com/Finch-API/finch-api-python/commit/17b56ad3b5b044e772adc4a6d1508cb1f532e41d))

## 1.41.0 (2025-11-09)

Full Changelog: [v1.40.0...v1.41.0](https://github.com/Finch-API/finch-api-python/compare/v1.40.0...v1.41.0)

### Features

* **api:** api update ([ed4e919](https://github.com/Finch-API/finch-api-python/commit/ed4e9191ba201f5f19afd33f5f1a76bdd80c90e6))

## 1.40.0 (2025-11-04)

Full Changelog: [v1.39.0...v1.40.0](https://github.com/Finch-API/finch-api-python/compare/v1.39.0...v1.40.0)

### Features

* **api:** api update ([669d930](https://github.com/Finch-API/finch-api-python/commit/669d93025793a2135a7c246e33dfff6af91904ca))

## 1.39.0 (2025-11-04)

Full Changelog: [v1.38.0...v1.39.0](https://github.com/Finch-API/finch-api-python/compare/v1.38.0...v1.39.0)

### Features

* **api:** update automated code reviewer selection ([aba7591](https://github.com/Finch-API/finch-api-python/commit/aba7591ef727511db9db8cd4ebd6f0574e9e0da5))

## 1.38.0 (2025-11-03)

Full Changelog: [v1.37.1...v1.38.0](https://github.com/Finch-API/finch-api-python/compare/v1.37.1...v1.38.0)

### Features

* **api:** api update ([08974d3](https://github.com/Finch-API/finch-api-python/commit/08974d35364590545c1cb9865f9cde672dac4a45))


### Chores

* **internal:** grammar fix (it's -&gt; its) ([2e947bc](https://github.com/Finch-API/finch-api-python/commit/2e947bc6d5917242e878e9863cfcd777059bf345))

## 1.37.1 (2025-10-31)

Full Changelog: [v1.37.0...v1.37.1](https://github.com/Finch-API/finch-api-python/compare/v1.37.0...v1.37.1)

### Bug Fixes

* **client:** close streams without requiring full consumption ([b614e0b](https://github.com/Finch-API/finch-api-python/commit/b614e0babf5c210ef96365d996a3bf0f72c5cd4c))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([f0b4163](https://github.com/Finch-API/finch-api-python/commit/f0b4163bb201412cdd322238191b74376670a05e))
* **ownership:** move from data to platform team ([#676](https://github.com/Finch-API/finch-api-python/issues/676)) ([b95a421](https://github.com/Finch-API/finch-api-python/commit/b95a421af86e436c2952b3c915b5cd9fadbd1330))

## 1.37.0 (2025-10-27)

Full Changelog: [v1.36.0...v1.37.0](https://github.com/Finch-API/finch-api-python/compare/v1.36.0...v1.37.0)

### Features

* **api:** api update ([87b2d65](https://github.com/Finch-API/finch-api-python/commit/87b2d65bc501fe885839ba1d6c5942cc01d203c9))
* **api:** api update ([831b170](https://github.com/Finch-API/finch-api-python/commit/831b170668e868574307830fc6eb419d4c281cc2))
* **api:** api update ([93a72d4](https://github.com/Finch-API/finch-api-python/commit/93a72d479f74907ce25e4117a225e76082ef6c9e))
* **api:** api update ([b676295](https://github.com/Finch-API/finch-api-python/commit/b676295b15b012c8388ca679ab9815e34ce457df))
* **api:** api update ([3b99127](https://github.com/Finch-API/finch-api-python/commit/3b9912772396d97b16f2b5dec275ffd5c46fc4ea))
* **api:** api update ([9885ba4](https://github.com/Finch-API/finch-api-python/commit/9885ba4aba34ab023117ed8cb03bf38bb8baaef2))
* **api:** api update ([8d08d1b](https://github.com/Finch-API/finch-api-python/commit/8d08d1b5226654243854f230bb34727ec5ac430b))
* **api:** api update ([647e7c6](https://github.com/Finch-API/finch-api-python/commit/647e7c62de07d1b7ee16e76592f3594b7bba373d))
* **api:** api update ([e014b8b](https://github.com/Finch-API/finch-api-python/commit/e014b8be6ee16d732b597dd93bcd5f0573c87254))


### Bug Fixes

* **compat:** compat with `pydantic&lt;2.8.0` when using additional fields ([2d12ad9](https://github.com/Finch-API/finch-api-python/commit/2d12ad9207864192d9166bdf21d61effeabc6ae9))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([993af10](https://github.com/Finch-API/finch-api-python/commit/993af10b90d38c53229108e40f1ebb657003d9d6))
* do not install brew dependencies in ./scripts/bootstrap by default ([d9ac7ed](https://github.com/Finch-API/finch-api-python/commit/d9ac7edae7fdda865513b488caa03bd305b29b58))
* **internal:** detect missing future annotations with ruff ([c1e5e28](https://github.com/Finch-API/finch-api-python/commit/c1e5e2841ec38f9d290169abd6320fb0b8438f2f))
* **internal:** update pydantic dependency ([1e72324](https://github.com/Finch-API/finch-api-python/commit/1e723242d8a86affd25c23a009318ed4da5e3374))
* **types:** change optional parameter type from NotGiven to Omit ([ae486ab](https://github.com/Finch-API/finch-api-python/commit/ae486abd5198b2aa15615108ef70281b1194666c))

## 1.36.0 (2025-09-08)

Full Changelog: [v1.35.0...v1.36.0](https://github.com/Finch-API/finch-api-python/compare/v1.35.0...v1.36.0)

### Features

* **api:** api update ([7098529](https://github.com/Finch-API/finch-api-python/commit/70985296c41b2121768010e8175dda535e070540))
* **api:** make client id, client secret optional again ([7e24c5d](https://github.com/Finch-API/finch-api-python/commit/7e24c5dfa95bc1bbfd438520ec624f79a35d89f8))
* improve future compat with pydantic v3 ([63bba93](https://github.com/Finch-API/finch-api-python/commit/63bba9314b61750f842622948e3a199bdc3c37d5))


### Chores

* **internal:** move mypy configurations to `pyproject.toml` file ([05aeaa7](https://github.com/Finch-API/finch-api-python/commit/05aeaa7b4c0a8558d075a0e67b678233888ca3fa))
* **tests:** simplify `get_platform` test ([13e718b](https://github.com/Finch-API/finch-api-python/commit/13e718b341b76e05c7c53bb4e0d92c6ccf69503f))

## 1.35.0 (2025-09-02)

Full Changelog: [v1.34.0...v1.35.0](https://github.com/Finch-API/finch-api-python/compare/v1.34.0...v1.35.0)

### Features

* **api:** api update ([7f1f3fc](https://github.com/Finch-API/finch-api-python/commit/7f1f3fcb12b896ae43df668d6825e6de895a0843))
* **types:** replace List[str] with SequenceNotStr in params ([7d41d8f](https://github.com/Finch-API/finch-api-python/commit/7d41d8fe116a14351d2f6aa569733c039f9a071f))


### Bug Fixes

* avoid newer type syntax ([c180618](https://github.com/Finch-API/finch-api-python/commit/c18061816f2c5d81d958cbf0fd7fd16b95fa7371))


### Chores

* **internal:** add Sequence related utils ([1c99d3a](https://github.com/Finch-API/finch-api-python/commit/1c99d3a79c85da901f81bfc94daa64317aedef19))
* **internal:** change ci workflow machines ([825d163](https://github.com/Finch-API/finch-api-python/commit/825d1637f7058c3d80092b6b07146653cc76432f))
* **internal:** minor formatting change ([7f1c96d](https://github.com/Finch-API/finch-api-python/commit/7f1c96d1ef47db7be85a93e602bfa612e50f04c1))
* **internal:** update pyright exclude list ([7b620cc](https://github.com/Finch-API/finch-api-python/commit/7b620cc5f0a89e2d1aab02065ff0af4e87b022ff))
* update github action ([5067831](https://github.com/Finch-API/finch-api-python/commit/50678319366698ef0d8ea19b6ae6d383e8b3725c))

## 1.34.0 (2025-08-20)

Full Changelog: [v1.33.0...v1.34.0](https://github.com/Finch-API/finch-api-python/compare/v1.33.0...v1.34.0)

### Features

* **api:** api update ([250dd73](https://github.com/Finch-API/finch-api-python/commit/250dd7334ae72a1e6c6b1c2e4578e796aa9a87ff))

## 1.33.0 (2025-08-12)

Full Changelog: [v1.32.0...v1.33.0](https://github.com/Finch-API/finch-api-python/compare/v1.32.0...v1.33.0)

### Features

* **api:** api update ([030c07d](https://github.com/Finch-API/finch-api-python/commit/030c07d05d08d04d4732134e285c51f74ce06d5a))
* **api:** api update ([00792da](https://github.com/Finch-API/finch-api-python/commit/00792da673687c39f2f15a522b00cd54508a956c))


### Chores

* **internal:** update comment in script ([9efeb7a](https://github.com/Finch-API/finch-api-python/commit/9efeb7a90337849c2cf09fc40884f8943d31714c))
* update @stainless-api/prism-cli to v5.15.0 ([0a5c874](https://github.com/Finch-API/finch-api-python/commit/0a5c874efeed941fa4fca1f5237ffee632b00ba0))

## 1.32.0 (2025-08-05)

Full Changelog: [v1.31.0...v1.32.0](https://github.com/Finch-API/finch-api-python/compare/v1.31.0...v1.32.0)

### Features

* **client:** support file upload requests ([d9be991](https://github.com/Finch-API/finch-api-python/commit/d9be991d91bed955eef215b0e5cd7256e803a66c))


### Chores

* **internal:** fix ruff target version ([7ae6fe6](https://github.com/Finch-API/finch-api-python/commit/7ae6fe67280401bc237ec7efdf3ce89e99a00484))

## 1.31.0 (2025-07-24)

Full Changelog: [v1.30.3...v1.31.0](https://github.com/Finch-API/finch-api-python/compare/v1.30.3...v1.31.0)

### Features

* **api:** api update ([1dd1ffa](https://github.com/Finch-API/finch-api-python/commit/1dd1fface4ca9b49a92bc319b233b7689f23b006))
* **api:** api update ([d0c7fd2](https://github.com/Finch-API/finch-api-python/commit/d0c7fd2ada777eba81f483ce11340c01aca1abe0))


### Bug Fixes

* **parsing:** ignore empty metadata ([acaec4b](https://github.com/Finch-API/finch-api-python/commit/acaec4b1fffcb4323e950cb393707724f2fa7e62))
* **parsing:** parse extra field types ([d14c906](https://github.com/Finch-API/finch-api-python/commit/d14c9060175c9a1e345f5507a9634c6d81683395))


### Chores

* **project:** add settings file for vscode ([a2c4c2a](https://github.com/Finch-API/finch-api-python/commit/a2c4c2a8d81e8086dd8c8962806415f087b132c5))

## 1.30.3 (2025-07-11)

Full Changelog: [v1.30.2...v1.30.3](https://github.com/Finch-API/finch-api-python/compare/v1.30.2...v1.30.3)

### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([f1fd42e](https://github.com/Finch-API/finch-api-python/commit/f1fd42e0dd7b4818b3d7fb73e2907b65fbc3889a))


### Chores

* **readme:** fix version rendering on pypi ([25058bc](https://github.com/Finch-API/finch-api-python/commit/25058bcdc9cfc70711c709bf452fb8a9819a571d))

## 1.30.2 (2025-07-09)

Full Changelog: [v1.30.1...v1.30.2](https://github.com/Finch-API/finch-api-python/compare/v1.30.1...v1.30.2)

### Bug Fixes

* **parsing:** correctly handle nested discriminated unions ([28bdcad](https://github.com/Finch-API/finch-api-python/commit/28bdcad5d94a336a9585c1ba646feee058143d88))


### Chores

* **package:** mark python 3.13 as supported ([837dbdf](https://github.com/Finch-API/finch-api-python/commit/837dbdf09c38f2472a3fcdab561a2a378c715ad8))

## 1.30.1 (2025-07-08)

Full Changelog: [v1.30.0...v1.30.1](https://github.com/Finch-API/finch-api-python/compare/v1.30.0...v1.30.1)

### Chores

* **internal:** bump pinned h11 dep ([5054292](https://github.com/Finch-API/finch-api-python/commit/505429238bdae903b720cd5d5a3cebf2f48d79ae))
* **internal:** codegen related update ([a65ea95](https://github.com/Finch-API/finch-api-python/commit/a65ea95987347ea607ed0b809223bb51860bf0d7))

## 1.30.0 (2025-07-02)

Full Changelog: [v1.29.0...v1.30.0](https://github.com/Finch-API/finch-api-python/compare/v1.29.0...v1.30.0)

### Features

* **api:** api update ([97ef62d](https://github.com/Finch-API/finch-api-python/commit/97ef62d11c21650cb6f34a69f3309cdbf034df86))
* **api:** api update ([68ed0de](https://github.com/Finch-API/finch-api-python/commit/68ed0de62a49c340a1ee7dc71d941d71b6d780c4))
* **api:** api update ([a31325e](https://github.com/Finch-API/finch-api-python/commit/a31325e6eeb04cfa725ceee5637b869dd02be1a8))
* **api:** api update ([b95ac19](https://github.com/Finch-API/finch-api-python/commit/b95ac1971a10372d70fc7ccdb3cf63f4411e9d2e))
* **client:** add follow_redirects request option ([f9bdda7](https://github.com/Finch-API/finch-api-python/commit/f9bdda77ef1fcb1460594a16f1b8726bbaad2b52))
* **client:** add support for aiohttp ([9529a96](https://github.com/Finch-API/finch-api-python/commit/9529a960260e47e147e10a9fec012f279089628b))


### Bug Fixes

* **ci:** correct conditional ([5bd88a7](https://github.com/Finch-API/finch-api-python/commit/5bd88a7228b013e66794a9731e3d3669d1a43321))
* **ci:** release-doctor — report correct token name ([d424f44](https://github.com/Finch-API/finch-api-python/commit/d424f44c05c5c05bf31b43e1da74acea40324553))
* **client:** correctly parse binary response | stream ([260c761](https://github.com/Finch-API/finch-api-python/commit/260c761024d36f0bb4efc3cf5a5e0e3c22b5f83e))
* **client:** fix PayStatementResponse body ([edcea6c](https://github.com/Finch-API/finch-api-python/commit/edcea6c7ac55661d3e46aec1c42576988b510dfc))
* **client:** manual fix ([d1dc8a4](https://github.com/Finch-API/finch-api-python/commit/d1dc8a4aa3df7a0199ab04958a766b56b3be0dc5))


### Chores

* **ci:** change upload type ([2d63eed](https://github.com/Finch-API/finch-api-python/commit/2d63eeda7540306cf29e14ac475c6f5cc740d768))
* **ci:** enable for pull requests ([3a05f2a](https://github.com/Finch-API/finch-api-python/commit/3a05f2a17a2f0067486b6c8427b2d50c18a79a80))
* **ci:** only run for pushes and fork pull requests ([398de61](https://github.com/Finch-API/finch-api-python/commit/398de612e40086b2814a79c2fcdd0d73bba289fc))
* **docs:** grammar improvements ([2d4a30e](https://github.com/Finch-API/finch-api-python/commit/2d4a30edc2f84fc7effc9b7719aae8ed51646338))
* **docs:** remove reference to rye shell ([2b6929f](https://github.com/Finch-API/finch-api-python/commit/2b6929f8eca16bff688b19907f38e05ad2d2b092))
* fix access tokens test ([8411cf6](https://github.com/Finch-API/finch-api-python/commit/8411cf6e5185b4f2dd70ac030d30d7c9808e55b5))
* **internal:** update conftest.py ([ed2f82d](https://github.com/Finch-API/finch-api-python/commit/ed2f82d6ecc8662e4717c9f7b75d912226c5df25))
* **readme:** update badges ([e27f6d8](https://github.com/Finch-API/finch-api-python/commit/e27f6d80e9b9bdbb23fa3a6c9cc84ecbbf790638))
* **tests:** add tests for httpx client instantiation & proxies ([e51c8f7](https://github.com/Finch-API/finch-api-python/commit/e51c8f78bb45e0c3dbce5dc67401390078a2fd33))
* **tests:** run tests in parallel ([25017c4](https://github.com/Finch-API/finch-api-python/commit/25017c43233e726dd80d1e7ca41eb02ec9456871))
* **tests:** skip endpoints with basic auth ([9548dd5](https://github.com/Finch-API/finch-api-python/commit/9548dd59525baf33a8d1977b132e93b2fe1d7f96))
* **tests:** skip some failing tests on the latest python versions ([668de92](https://github.com/Finch-API/finch-api-python/commit/668de928c9cd69af00755b2a201f3e26a24f9630))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([c17f081](https://github.com/Finch-API/finch-api-python/commit/c17f0817149ae17fe866bc79f8613cbccc0ded72))

## 1.29.0 (2025-05-16)

Full Changelog: [v1.28.0...v1.29.0](https://github.com/Finch-API/finch-api-python/compare/v1.28.0...v1.29.0)

### Features

* **api:** api update ([574a3f7](https://github.com/Finch-API/finch-api-python/commit/574a3f74cf52773916bf81bc036b6db2d8c6c55f))

## 1.28.0 (2025-05-16)

Full Changelog: [v1.27.0...v1.28.0](https://github.com/Finch-API/finch-api-python/compare/v1.27.0...v1.28.0)

### Features

* **api:** api update ([c7b3f90](https://github.com/Finch-API/finch-api-python/commit/c7b3f909350f259f8798c6e372088c76cf9036c0))

## 1.27.0 (2025-05-16)

Full Changelog: [v1.26.1...v1.27.0](https://github.com/Finch-API/finch-api-python/compare/v1.26.1...v1.27.0)

### Features

* **api:** api update ([abc60a2](https://github.com/Finch-API/finch-api-python/commit/abc60a28fc9fe40464299491ae8209259f8bca78))
* **api:** api update ([fd20b60](https://github.com/Finch-API/finch-api-python/commit/fd20b60e775673b78edeb40771d8af7f7a55bb08))
* **api:** api update ([0af1c84](https://github.com/Finch-API/finch-api-python/commit/0af1c8443ffd922047b0f4f892f712668c9f54c9))


### Chores

* **ci:** fix installation instructions ([ac6a9d8](https://github.com/Finch-API/finch-api-python/commit/ac6a9d8edf95f3343dd38f09693fc7ff22cebd91))
* **ci:** upload sdks to package manager ([c867997](https://github.com/Finch-API/finch-api-python/commit/c86799760455e97fca934c83e2eef0986d7f8e89))

## 1.26.1 (2025-05-09)

Full Changelog: [v1.26.0...v1.26.1](https://github.com/Finch-API/finch-api-python/compare/v1.26.0...v1.26.1)

### Bug Fixes

* **package:** support direct resource imports ([d2062bb](https://github.com/Finch-API/finch-api-python/commit/d2062bbf18bd0345c9e53019661359198f970a57))


### Chores

* fix formatting ([75885aa](https://github.com/Finch-API/finch-api-python/commit/75885aa2ab70df9b3916ceb3444b943b4df22153))
* **internal:** avoid lint errors in pagination expressions ([5dce648](https://github.com/Finch-API/finch-api-python/commit/5dce648eafef19e583d80f71dfa95af0b7235640))


### Documentation

* remove or fix invalid readme examples ([e3d4bfd](https://github.com/Finch-API/finch-api-python/commit/e3d4bfd1ad22f6422739b7aefc3c0fc4a7d1b6e7))

## 1.26.0 (2025-05-08)

Full Changelog: [v1.25.0...v1.26.0](https://github.com/Finch-API/finch-api-python/compare/v1.25.0...v1.26.0)

### Features

* **api:** api update ([bbaa065](https://github.com/Finch-API/finch-api-python/commit/bbaa0656797f95c979a20dfeeaf0a36eec93c72b))
* **api:** api update ([435d475](https://github.com/Finch-API/finch-api-python/commit/435d47510c5746b63fa7693e1b844a010655e58d))
* **api:** api update ([1fbbcfa](https://github.com/Finch-API/finch-api-python/commit/1fbbcfadaf74e098cca60988083ffb341a35d26b))
* **api:** api update ([a6df7d1](https://github.com/Finch-API/finch-api-python/commit/a6df7d18bd6f1bf7333c12f4ab6da43c1a2d9a7e))
* **api:** api update ([ebbed03](https://github.com/Finch-API/finch-api-python/commit/ebbed03e8849ea81a316fdf22cacbf048e4acc99))
* **api:** api update ([d47842a](https://github.com/Finch-API/finch-api-python/commit/d47842a1a0fe6524649c6f159a23a5679a840c19))
* **api:** api update ([24da06a](https://github.com/Finch-API/finch-api-python/commit/24da06a214b10d46594f6256c538d39ceca8352f))
* **api:** api update ([388e39c](https://github.com/Finch-API/finch-api-python/commit/388e39c6adc5a39690220b7be5b8a754a845c4ca))
* **api:** api update ([f4f6ed4](https://github.com/Finch-API/finch-api-python/commit/f4f6ed4f068f0e46f2f5b62e70c021bfb43e22f5))
* **api:** api update ([4cd4be9](https://github.com/Finch-API/finch-api-python/commit/4cd4be9d82bfd0faea1fe30aac7dbbb9d54ac76b))
* **api:** api update ([61ef456](https://github.com/Finch-API/finch-api-python/commit/61ef4565dfd90805361c46842bf0a41eb69b0aef))
* **api:** api update ([f07e754](https://github.com/Finch-API/finch-api-python/commit/f07e754efdb1eade0ec73525e1f49db5e65eded6))
* **api:** api update ([8a699b4](https://github.com/Finch-API/finch-api-python/commit/8a699b4a44565c24703ea63f7be16a1f50fea188))
* **api:** api update ([53a339f](https://github.com/Finch-API/finch-api-python/commit/53a339f1f21f456dbfd5d94337cf8c5f710cd80f))
* **api:** api update ([2954f3e](https://github.com/Finch-API/finch-api-python/commit/2954f3ef8117a57b656ce493806c906d91f86c43))
* **api:** api update ([55b0723](https://github.com/Finch-API/finch-api-python/commit/55b0723e8791d0ef8414c30443946920e8e54c9b))
* **api:** api update ([21a0e16](https://github.com/Finch-API/finch-api-python/commit/21a0e160732aa8524f8a086314e9ab2297f08843))


### Chores

* **internal:** avoid errors for isinstance checks on proxies ([9fb0e38](https://github.com/Finch-API/finch-api-python/commit/9fb0e3875bfc23d6a26ee0dbaf58049c4ee09b37))
* use lazy imports for resources ([1279854](https://github.com/Finch-API/finch-api-python/commit/1279854fd435932e1e52c8106f11f8440c8ffb48))

## 1.25.0 (2025-04-23)

Full Changelog: [v1.24.0...v1.25.0](https://github.com/Finch-API/finch-api-python/compare/v1.24.0...v1.25.0)

### Features

* **api:** api update ([176d774](https://github.com/Finch-API/finch-api-python/commit/176d774f1ae10f0b37dd430c7f51cff4dd664db0))


### Bug Fixes

* **pydantic v1:** more robust ModelField.annotation check ([579eedd](https://github.com/Finch-API/finch-api-python/commit/579eeddd1fcbbe147add3aa929ee4767e2b43e83))


### Chores

* broadly detect json family of content-type headers ([2864fa8](https://github.com/Finch-API/finch-api-python/commit/2864fa89555340d8e654cd17bdc3ee089eaee3a3))
* **ci:** only use depot for staging repos ([e8a6836](https://github.com/Finch-API/finch-api-python/commit/e8a6836f06bd970a5ac10189753aa1778feea6ef))
* **ci:** run on more branches and use depot runners ([5203afe](https://github.com/Finch-API/finch-api-python/commit/5203afee32ed62d01217ee6bddc41770fb1deccd))
* **internal:** fix list file params ([42ed0b1](https://github.com/Finch-API/finch-api-python/commit/42ed0b1e0e0e5791b90f5ca9c09fd3614bf86067))
* **internal:** minor formatting changes ([f517369](https://github.com/Finch-API/finch-api-python/commit/f5173692369bdbf1223d2b89be54cc43fe95e50a))
* **internal:** refactor retries to not use recursion ([64f0107](https://github.com/Finch-API/finch-api-python/commit/64f01072073a9ffc71e2fe274179df4f372953f0))

## 1.24.0 (2025-04-22)

Full Changelog: [v1.23.1...v1.24.0](https://github.com/Finch-API/finch-api-python/compare/v1.23.1...v1.24.0)

### Features

* **api:** api update ([413f186](https://github.com/Finch-API/finch-api-python/commit/413f186d7136681b6c7a99fe65255d9ca1fea927))


### Chores

* **ci:** add timeout thresholds for CI jobs ([2371362](https://github.com/Finch-API/finch-api-python/commit/2371362a02516444916f738f2be85d97fdf1297a))
* **internal:** import reformatting ([e3c3f1e](https://github.com/Finch-API/finch-api-python/commit/e3c3f1ea2e693e1732b77b3b392548e77e646190))

## 1.23.1 (2025-04-22)

Full Changelog: [v1.23.0...v1.23.1](https://github.com/Finch-API/finch-api-python/compare/v1.23.0...v1.23.1)

### Bug Fixes

* **client:** revert "send all configured auth headers" ([8a2045e](https://github.com/Finch-API/finch-api-python/commit/8a2045ebf381fe2081ced51d743dfd5687171133))

## 1.23.0 (2025-04-21)

Full Changelog: [v1.22.0...v1.23.0](https://github.com/Finch-API/finch-api-python/compare/v1.22.0...v1.23.0)

### Features

* **api:** api update ([6355866](https://github.com/Finch-API/finch-api-python/commit/6355866b36eba70636f458528a9db94d24b38998))


### Bug Fixes

* **internal:** fix fixture import lint ([a4d1919](https://github.com/Finch-API/finch-api-python/commit/a4d19190d65a235e57eb1895645059b01df3332b))


### Chores

* **internal:** base client updates ([dd645de](https://github.com/Finch-API/finch-api-python/commit/dd645de5788da66d69a639904ab95c72eae09a48))
* **internal:** bump pyright version ([9a19507](https://github.com/Finch-API/finch-api-python/commit/9a1950770cb00259bf703f270065252b2a5858b6))
* **internal:** update models test ([8fca672](https://github.com/Finch-API/finch-api-python/commit/8fca67214e73ed85bb66e9fbec2dd2e9454538ac))

## 1.22.0 (2025-04-14)

Full Changelog: [v1.21.1...v1.22.0](https://github.com/Finch-API/finch-api-python/compare/v1.21.1...v1.22.0)

### Features

* **api:** api update ([5315bac](https://github.com/Finch-API/finch-api-python/commit/5315bacbbdfd7c52b2aa58f2f48537f234e5e1bd))


### Chores

* **client:** minor internal fixes ([92fff7e](https://github.com/Finch-API/finch-api-python/commit/92fff7e2050e32f8d008bc543542f54e680e4713))
* **internal:** update pyright settings ([249e51a](https://github.com/Finch-API/finch-api-python/commit/249e51ae23b625f6ac3c7b6b901f6d82a830ca81))

## 1.21.1 (2025-04-11)

Full Changelog: [v1.21.0...v1.21.1](https://github.com/Finch-API/finch-api-python/compare/v1.21.0...v1.21.1)

### Bug Fixes

* **perf:** optimize some hot paths ([4fe846e](https://github.com/Finch-API/finch-api-python/commit/4fe846ea14d90fb142eb1d2b3d7fa259326604f8))
* **perf:** skip traversing types for NotGiven values ([c6df147](https://github.com/Finch-API/finch-api-python/commit/c6df1471d194dcad32a5ab771f8a7fe19e904f9f))

## 1.21.0 (2025-04-09)

Full Changelog: [v1.20.1...v1.21.0](https://github.com/Finch-API/finch-api-python/compare/v1.20.1...v1.21.0)

### Features

* **api:** add models for hrs benefits individuals async responses ([6452c2c](https://github.com/Finch-API/finch-api-python/commit/6452c2ce11111b2eba1c2cb941ccd32fdd1c5a82))
* **api:** api update ([#646](https://github.com/Finch-API/finch-api-python/issues/646)) ([7ac8751](https://github.com/Finch-API/finch-api-python/commit/7ac875106bdcfb8bfb097b971f48ecd88d06c26a))
* **api:** benefits mutation API endpoints (create benefit, update benefit, enroll individual, unenroll individual) now properly return async response types ([#649](https://github.com/Finch-API/finch-api-python/issues/649)) ([4109f6c](https://github.com/Finch-API/finch-api-python/commit/4109f6cd3a880cab1e7ca9d90d8a29cf0ce737f4))


### Chores

* fix typo ([8772010](https://github.com/Finch-API/finch-api-python/commit/8772010e01df66a41bae7b5689bf7af20f2c0411))
* fix typo ([#650](https://github.com/Finch-API/finch-api-python/issues/650)) ([17dc2ea](https://github.com/Finch-API/finch-api-python/commit/17dc2ea50995d6883ad07a77a4c039a8c097253f))
* **internal:** expand CI branch coverage ([#648](https://github.com/Finch-API/finch-api-python/issues/648)) ([bc6c22d](https://github.com/Finch-API/finch-api-python/commit/bc6c22d497fe8bb886e34095b01016904fe8258d))
* **internal:** reduce CI branch coverage ([bad1202](https://github.com/Finch-API/finch-api-python/commit/bad1202ad8b8e73fb4ae4c8624405997c2ad33e2))

## 1.20.1 (2025-04-08)

Full Changelog: [v1.20.0...v1.20.1](https://github.com/Finch-API/finch-api-python/compare/v1.20.0...v1.20.1)

### Bug Fixes

* **client:** send all configured auth headers ([#643](https://github.com/Finch-API/finch-api-python/issues/643)) ([b91fc64](https://github.com/Finch-API/finch-api-python/commit/b91fc64410c673f9a078eef8084743ea05cada0b))


### Chores

* **internal:** codegen related update ([#641](https://github.com/Finch-API/finch-api-python/issues/641)) ([89df119](https://github.com/Finch-API/finch-api-python/commit/89df119f02f94e79d7fa75ba2a78b568624328bc))
* **internal:** slight transform perf improvement ([#644](https://github.com/Finch-API/finch-api-python/issues/644)) ([e6e04cc](https://github.com/Finch-API/finch-api-python/commit/e6e04cc0dfce27441214d1f0781cec1b56c0243b))
* **tests:** improve enum examples ([#645](https://github.com/Finch-API/finch-api-python/issues/645)) ([8e81d76](https://github.com/Finch-API/finch-api-python/commit/8e81d760fc7761ef583d3407eaa9640d6301ea8c))

## 1.20.0 (2025-04-04)

Full Changelog: [v1.19.0...v1.20.0](https://github.com/Finch-API/finch-api-python/compare/v1.19.0...v1.20.0)

### Features

* **api:** add new endpoints for pay statement items ([#638](https://github.com/Finch-API/finch-api-python/issues/638)) ([f7ec780](https://github.com/Finch-API/finch-api-python/commit/f7ec780012d94be05afb1b65cbbbcc1930be2c55))
* **api:** api update ([#633](https://github.com/Finch-API/finch-api-python/issues/633)) ([cb0dc56](https://github.com/Finch-API/finch-api-python/commit/cb0dc5609828467bfc647badf208f7b3ca05b763))
* **api:** api update ([#635](https://github.com/Finch-API/finch-api-python/issues/635)) ([9accf06](https://github.com/Finch-API/finch-api-python/commit/9accf06c45b602cc333ba1b47ad615b159c23080))
* **api:** api update ([#636](https://github.com/Finch-API/finch-api-python/issues/636)) ([4b822a0](https://github.com/Finch-API/finch-api-python/commit/4b822a0d837333d0a6e4ac0c5b20a4226b64097b))
* **api:** manual updates ([#639](https://github.com/Finch-API/finch-api-python/issues/639)) ([fd1f40b](https://github.com/Finch-API/finch-api-python/commit/fd1f40b4103d43758bb682c4e1178e73c123b713))


### Chores

* **internal:** remove trailing character ([#637](https://github.com/Finch-API/finch-api-python/issues/637)) ([0334e6e](https://github.com/Finch-API/finch-api-python/commit/0334e6ec5e2051ff57a862135399ab2ea1ff2496))

## 1.19.0 (2025-03-31)

Full Changelog: [v1.18.0...v1.19.0](https://github.com/Finch-API/finch-api-python/compare/v1.18.0...v1.19.0)

### Features

* **api:** api update ([#630](https://github.com/Finch-API/finch-api-python/issues/630)) ([1c0325c](https://github.com/Finch-API/finch-api-python/commit/1c0325c26c2217de075465aa1dfdc80ae2237019))

## 1.18.0 (2025-03-27)

Full Changelog: [v1.17.0...v1.18.0](https://github.com/Finch-API/finch-api-python/compare/v1.17.0...v1.18.0)

### Features

* **api:** api update ([#628](https://github.com/Finch-API/finch-api-python/issues/628)) ([76a29b9](https://github.com/Finch-API/finch-api-python/commit/76a29b94aff3e0e7f43b4ffa4925bd53e8726fe5))


### Chores

* fix typos ([#626](https://github.com/Finch-API/finch-api-python/issues/626)) ([632cafa](https://github.com/Finch-API/finch-api-python/commit/632cafab74c4a98a54cd64729512761d1d0a8257))

## 1.17.0 (2025-03-25)

Full Changelog: [v1.16.0...v1.17.0](https://github.com/Finch-API/finch-api-python/compare/v1.16.0...v1.17.0)

### Features

* **api:** api update ([#624](https://github.com/Finch-API/finch-api-python/issues/624)) ([6179f15](https://github.com/Finch-API/finch-api-python/commit/6179f1558884a9f1663f65496d7b15957b710ae8))
* **api:** manual updates ([#612](https://github.com/Finch-API/finch-api-python/issues/612)) ([ac90061](https://github.com/Finch-API/finch-api-python/commit/ac900617af1bc37b728cbbc69ba22c5061ffddb7))


### Bug Fixes

* **ci:** ensure pip is always available ([#622](https://github.com/Finch-API/finch-api-python/issues/622)) ([bffb854](https://github.com/Finch-API/finch-api-python/commit/bffb8540f25ba56cfeb452d0c92dbadb291d88e9))
* **ci:** remove publishing patch ([#623](https://github.com/Finch-API/finch-api-python/issues/623)) ([419c35a](https://github.com/Finch-API/finch-api-python/commit/419c35ad3f89c7da406c33a67069f0e8a7937aa4))
* **types:** handle more discriminated union shapes ([#621](https://github.com/Finch-API/finch-api-python/issues/621)) ([971eac8](https://github.com/Finch-API/finch-api-python/commit/971eac8aef3ad9a5b87b70567726cb0c524b9251))


### Chores

* **docs:** update client docstring ([#610](https://github.com/Finch-API/finch-api-python/issues/610)) ([2bae32b](https://github.com/Finch-API/finch-api-python/commit/2bae32b4504f2e17d53238d2ef7c6267c9d19636))
* **internal:** bump rye to 0.44.0 ([#619](https://github.com/Finch-API/finch-api-python/issues/619)) ([c62de3c](https://github.com/Finch-API/finch-api-python/commit/c62de3cf8821a5bfb814547c68939e78411d0681))
* **internal:** codegen related update ([#611](https://github.com/Finch-API/finch-api-python/issues/611)) ([f397f20](https://github.com/Finch-API/finch-api-python/commit/f397f2097d2d349d16a46c2fbf79432c6d48290c))
* **internal:** codegen related update ([#614](https://github.com/Finch-API/finch-api-python/issues/614)) ([6dd5f30](https://github.com/Finch-API/finch-api-python/commit/6dd5f30dfb8eb5b82500fd18e9472813b84bfdfc))
* **internal:** codegen related update ([#615](https://github.com/Finch-API/finch-api-python/issues/615)) ([1ffccaf](https://github.com/Finch-API/finch-api-python/commit/1ffccafbb26c672fdea41495b91774babb9cdb06))
* **internal:** codegen related update ([#617](https://github.com/Finch-API/finch-api-python/issues/617)) ([9c2b530](https://github.com/Finch-API/finch-api-python/commit/9c2b530e4a89d19276ba031558bc9f077069aa92))
* **internal:** codegen related update ([#620](https://github.com/Finch-API/finch-api-python/issues/620)) ([735fb42](https://github.com/Finch-API/finch-api-python/commit/735fb42343c68e6e484a0ac962c0946fc4643659))
* **internal:** remove extra empty newlines ([#618](https://github.com/Finch-API/finch-api-python/issues/618)) ([a18d4b5](https://github.com/Finch-API/finch-api-python/commit/a18d4b59192e8efdd5ce03d6e3e88fcc0135f9ec))


### Documentation

* update URLs from stainlessapi.com to stainless.com ([#608](https://github.com/Finch-API/finch-api-python/issues/608)) ([5df7857](https://github.com/Finch-API/finch-api-python/commit/5df78577187ab33565e3cc2b72fcd0a51c9531db))

## 1.16.0 (2025-02-27)

Full Changelog: [v1.15.0...v1.16.0](https://github.com/Finch-API/finch-api-python/compare/v1.15.0...v1.16.0)

### Features

* **api:** api update ([#605](https://github.com/Finch-API/finch-api-python/issues/605)) ([3967436](https://github.com/Finch-API/finch-api-python/commit/3967436c42269da3e164c1351297e64b841fdf04))

## 1.15.0 (2025-02-26)

Full Changelog: [v1.14.2...v1.15.0](https://github.com/Finch-API/finch-api-python/compare/v1.14.2...v1.15.0)

### Features

* **api:** api update ([#602](https://github.com/Finch-API/finch-api-python/issues/602)) ([7b60c37](https://github.com/Finch-API/finch-api-python/commit/7b60c3799d7e28af677d7f040563f011acc8475b))
* **client:** allow passing `NotGiven` for body ([#600](https://github.com/Finch-API/finch-api-python/issues/600)) ([29b8a08](https://github.com/Finch-API/finch-api-python/commit/29b8a08066e6f35ebde9625debb18ed91733618c))


### Bug Fixes

* **client:** mark some request bodies as optional ([29b8a08](https://github.com/Finch-API/finch-api-python/commit/29b8a08066e6f35ebde9625debb18ed91733618c))


### Chores

* **internal:** codegen related update ([#598](https://github.com/Finch-API/finch-api-python/issues/598)) ([065fc91](https://github.com/Finch-API/finch-api-python/commit/065fc914bcbb3848fbdf62083d289e168f782acd))
* **internal:** fix devcontainers setup ([#601](https://github.com/Finch-API/finch-api-python/issues/601)) ([c1c9f5a](https://github.com/Finch-API/finch-api-python/commit/c1c9f5a17fb7094d0f4c198473b7788089e08750))
* **internal:** properly set __pydantic_private__ ([#603](https://github.com/Finch-API/finch-api-python/issues/603)) ([0119042](https://github.com/Finch-API/finch-api-python/commit/0119042284b4d0fbf4205f41eb8e08cece7889b6))

## 1.14.2 (2025-02-11)

Full Changelog: [v1.14.1...v1.14.2](https://github.com/Finch-API/finch-api-python/compare/v1.14.1...v1.14.2)

### Chores

* **internal:** codegen related update ([#595](https://github.com/Finch-API/finch-api-python/issues/595)) ([aebf66b](https://github.com/Finch-API/finch-api-python/commit/aebf66b5e4039bdd6edd9f04edde2113a980fca2))

## 1.14.1 (2025-02-10)

Full Changelog: [v1.14.0...v1.14.1](https://github.com/Finch-API/finch-api-python/compare/v1.14.0...v1.14.1)

### Documentation

* **readme:** update example snippets ([#592](https://github.com/Finch-API/finch-api-python/issues/592)) ([3e73768](https://github.com/Finch-API/finch-api-python/commit/3e73768025b6204a3d85ea7ae08e74a82235f050))

## 1.14.0 (2025-02-06)

Full Changelog: [v1.13.3...v1.14.0](https://github.com/Finch-API/finch-api-python/compare/v1.13.3...v1.14.0)

### Features

* **api:** api update ([#582](https://github.com/Finch-API/finch-api-python/issues/582)) ([1568147](https://github.com/Finch-API/finch-api-python/commit/1568147b9ba15f131b87d34fbb4b66f0049b160e))
* **api:** api update ([#584](https://github.com/Finch-API/finch-api-python/issues/584)) ([79bb13f](https://github.com/Finch-API/finch-api-python/commit/79bb13f68f07f41ef9342110bf481f3d134644a4))
* **api:** api update ([#585](https://github.com/Finch-API/finch-api-python/issues/585)) ([fe082cb](https://github.com/Finch-API/finch-api-python/commit/fe082cb9386df1bf4cd0e897505b8e7d750bd53b))
* **client:** send `X-Stainless-Read-Timeout` header ([#588](https://github.com/Finch-API/finch-api-python/issues/588)) ([70ca350](https://github.com/Finch-API/finch-api-python/commit/70ca350878ae0e7b9f5c7ef4bbcd8f086cf91dd8))


### Chores

* **internal:** bummp ruff dependency ([#587](https://github.com/Finch-API/finch-api-python/issues/587)) ([592b7cc](https://github.com/Finch-API/finch-api-python/commit/592b7ccde3e2d8071aa030bde5cf24264b0d865b))
* **internal:** change default timeout to an int ([#586](https://github.com/Finch-API/finch-api-python/issues/586)) ([4835451](https://github.com/Finch-API/finch-api-python/commit/4835451ae07ada92da7b531088d6a950f0009f63))
* **internal:** codegen related update ([#583](https://github.com/Finch-API/finch-api-python/issues/583)) ([a26a626](https://github.com/Finch-API/finch-api-python/commit/a26a626a063c71cd055068a288ae53f543d73144))
* **internal:** fix type traversing dictionary params ([#589](https://github.com/Finch-API/finch-api-python/issues/589)) ([b3157d7](https://github.com/Finch-API/finch-api-python/commit/b3157d73258d1a1976e6d9155f8b210e175de57c))
* **internal:** minor formatting changes ([#580](https://github.com/Finch-API/finch-api-python/issues/580)) ([63a905c](https://github.com/Finch-API/finch-api-python/commit/63a905c643203ca1e525f02f66b73800ecd83416))
* **internal:** minor type handling changes ([#590](https://github.com/Finch-API/finch-api-python/issues/590)) ([f37f226](https://github.com/Finch-API/finch-api-python/commit/f37f226ff334f387a6c1a5fe1f1fa18c31533a47))

## 1.13.3 (2025-01-21)

Full Changelog: [v1.13.2...v1.13.3](https://github.com/Finch-API/finch-api-python/compare/v1.13.2...v1.13.3)

### Bug Fixes

* **tests:** make test_get_platform less flaky ([#576](https://github.com/Finch-API/finch-api-python/issues/576)) ([6b6b36c](https://github.com/Finch-API/finch-api-python/commit/6b6b36cf740f3d403b8f874f9d6b6b56c9942fe4))


### Chores

* **internal:** avoid pytest-asyncio deprecation warning ([#577](https://github.com/Finch-API/finch-api-python/issues/577)) ([54f644a](https://github.com/Finch-API/finch-api-python/commit/54f644aacd018a5bbc7a76e530f4fe5ceec8d874))
* **internal:** bump pyright dependency ([#574](https://github.com/Finch-API/finch-api-python/issues/574)) ([24ccfc8](https://github.com/Finch-API/finch-api-python/commit/24ccfc8732a8c6e9819b37a9d30651fe1ab565fd))
* **internal:** minor style changes ([#578](https://github.com/Finch-API/finch-api-python/issues/578)) ([ed9a105](https://github.com/Finch-API/finch-api-python/commit/ed9a105b2ac4ee283a191fdecf26105ed4aa62ad))
* **internal:** update deps ([#572](https://github.com/Finch-API/finch-api-python/issues/572)) ([40c663f](https://github.com/Finch-API/finch-api-python/commit/40c663f4be579ea1451ae489055e9d1b381f33d6))


### Documentation

* **raw responses:** fix duplicate `the` ([#575](https://github.com/Finch-API/finch-api-python/issues/575)) ([ae1b97a](https://github.com/Finch-API/finch-api-python/commit/ae1b97a538f2eb075a8ff1f38ab8ab2e9ec0e2b6))

## 1.13.2 (2025-01-10)

Full Changelog: [v1.13.1...v1.13.2](https://github.com/Finch-API/finch-api-python/compare/v1.13.1...v1.13.2)

### Bug Fixes

* correctly handle deserialising `cls` fields ([#569](https://github.com/Finch-API/finch-api-python/issues/569)) ([95dac49](https://github.com/Finch-API/finch-api-python/commit/95dac4927e34c6dd129bab416d890e148bef9b60))

## 1.13.1 (2025-01-08)

Full Changelog: [v1.13.0...v1.13.1](https://github.com/Finch-API/finch-api-python/compare/v1.13.0...v1.13.1)

### Chores

* **internal:** codegen related update ([#567](https://github.com/Finch-API/finch-api-python/issues/567)) ([fde0502](https://github.com/Finch-API/finch-api-python/commit/fde0502ffd4a3a9bba553ae38e7763bb650c6e92))


### Documentation

* fix typos ([#564](https://github.com/Finch-API/finch-api-python/issues/564)) ([4f7491f](https://github.com/Finch-API/finch-api-python/commit/4f7491f59a349785250508c284d85a7d0aadd320))
* more typo fixes ([#566](https://github.com/Finch-API/finch-api-python/issues/566)) ([1ebaf62](https://github.com/Finch-API/finch-api-python/commit/1ebaf6258ea3e9ca7a6401f9554aec548a4a0653))

## 1.13.0 (2025-01-07)

Full Changelog: [v1.12.1...v1.13.0](https://github.com/Finch-API/finch-api-python/compare/v1.12.1...v1.13.0)

### Features

* **api:** manual updates ([#559](https://github.com/Finch-API/finch-api-python/issues/559)) ([10436fd](https://github.com/Finch-API/finch-api-python/commit/10436fd733810677d488b32feb4799801b9a8f90))


### Bug Fixes

* **client:** only call .close() when needed ([#561](https://github.com/Finch-API/finch-api-python/issues/561)) ([679e438](https://github.com/Finch-API/finch-api-python/commit/679e4380cd91699210a45cc7b17129370a72f45c))

## 1.12.1 (2025-01-07)

Full Changelog: [v1.12.0...v1.12.1](https://github.com/Finch-API/finch-api-python/compare/v1.12.0...v1.12.1)

### Chores

* add missing isclass check ([#556](https://github.com/Finch-API/finch-api-python/issues/556)) ([4b82e52](https://github.com/Finch-API/finch-api-python/commit/4b82e52af15f1f22f5b6e0212700ac301d0bc782))
* **internal:** bump httpx dependency ([#557](https://github.com/Finch-API/finch-api-python/issues/557)) ([22b533f](https://github.com/Finch-API/finch-api-python/commit/22b533ff97e4931dfb5a71e1e2d783ab843d0115))
* **internal:** codegen related update ([#554](https://github.com/Finch-API/finch-api-python/issues/554)) ([5db22d6](https://github.com/Finch-API/finch-api-python/commit/5db22d66a864bac7e7caeae7d3f168cbd2d76c0d))

## 1.12.0 (2024-12-17)

Full Changelog: [v1.11.0...v1.12.0](https://github.com/Finch-API/finch-api-python/compare/v1.11.0...v1.12.0)

### Features

* **api:** api update ([#539](https://github.com/Finch-API/finch-api-python/issues/539)) ([8808bc2](https://github.com/Finch-API/finch-api-python/commit/8808bc28d454383cc3375261c5fd68040ba1f63e))
* **api:** api update ([#542](https://github.com/Finch-API/finch-api-python/issues/542)) ([bf7e2d0](https://github.com/Finch-API/finch-api-python/commit/bf7e2d04a43f70b3dd034ea5d9aae240f21aa271))
* **api:** api update ([#545](https://github.com/Finch-API/finch-api-python/issues/545)) ([838c2e1](https://github.com/Finch-API/finch-api-python/commit/838c2e12252ee85f1e01c54b18563190f2afa331))
* **api:** api update ([#546](https://github.com/Finch-API/finch-api-python/issues/546)) ([3fc385f](https://github.com/Finch-API/finch-api-python/commit/3fc385f739eb1d566d3b93a738795f9a0cc76ddf))
* **api:** api update ([#551](https://github.com/Finch-API/finch-api-python/issues/551)) ([de22285](https://github.com/Finch-API/finch-api-python/commit/de222853bcf92960f3fc27668d66f2df06d13c23))


### Chores

* **internal:** add support for TypeAliasType ([#544](https://github.com/Finch-API/finch-api-python/issues/544)) ([0b2d28e](https://github.com/Finch-API/finch-api-python/commit/0b2d28e6721227e13ff9f5a9f99cec896532d6cd))
* **internal:** bump pydantic dependency ([#540](https://github.com/Finch-API/finch-api-python/issues/540)) ([a6bbbbf](https://github.com/Finch-API/finch-api-python/commit/a6bbbbfd913a3900b0d69dcbc0df6869c4e30f1d))
* **internal:** bump pyright ([#537](https://github.com/Finch-API/finch-api-python/issues/537)) ([1233851](https://github.com/Finch-API/finch-api-python/commit/123385153a2babb6771c64bc3712f5f50a31c4cd))
* **internal:** bump pyright ([#543](https://github.com/Finch-API/finch-api-python/issues/543)) ([3310b4b](https://github.com/Finch-API/finch-api-python/commit/3310b4bcf1a29c2a966b0c32b8acc91f6955db4e))
* **internal:** codegen related update ([#535](https://github.com/Finch-API/finch-api-python/issues/535)) ([9bd789d](https://github.com/Finch-API/finch-api-python/commit/9bd789d78363cb269be7e6b213de5d5ba40448cd))
* **internal:** fix some typos ([#552](https://github.com/Finch-API/finch-api-python/issues/552)) ([0f1f7c8](https://github.com/Finch-API/finch-api-python/commit/0f1f7c8bb990280d63ec21177f84b4cc7d431cff))
* **internal:** remove some duplicated imports ([#547](https://github.com/Finch-API/finch-api-python/issues/547)) ([7bfcea0](https://github.com/Finch-API/finch-api-python/commit/7bfcea02a906fb2e2d811186b4bc2f46e1ac61e0))
* **internal:** updated imports ([#548](https://github.com/Finch-API/finch-api-python/issues/548)) ([aa2ca67](https://github.com/Finch-API/finch-api-python/commit/aa2ca675334c9058759c96662219e2efc3d35aa8))
* make the `Omit` type public ([#538](https://github.com/Finch-API/finch-api-python/issues/538)) ([02a3af8](https://github.com/Finch-API/finch-api-python/commit/02a3af89c699d07d41c3ca28e8e92082935254ca))


### Documentation

* **readme:** example snippet for client context manager ([#550](https://github.com/Finch-API/finch-api-python/issues/550)) ([a5fff19](https://github.com/Finch-API/finch-api-python/commit/a5fff19f34774cef04415d99b744258f8e966c36))
* **readme:** fix http client proxies example ([#541](https://github.com/Finch-API/finch-api-python/issues/541)) ([35049ae](https://github.com/Finch-API/finch-api-python/commit/35049aefde2604411e4ecc5b8abaf1cc9a327164))

## 1.11.0 (2024-11-28)

Full Changelog: [v1.10.1...v1.11.0](https://github.com/Finch-API/finch-api-python/compare/v1.10.1...v1.11.0)

### Features

* **api:** api update ([#532](https://github.com/Finch-API/finch-api-python/issues/532)) ([821a77f](https://github.com/Finch-API/finch-api-python/commit/821a77fa1011aa5caa323e451b344f66f36a48eb))


### Bug Fixes

* **client:** compat with new httpx 0.28.0 release ([#533](https://github.com/Finch-API/finch-api-python/issues/533)) ([f5e151c](https://github.com/Finch-API/finch-api-python/commit/f5e151cb90b0acc31a535a70b9b42ec98000c1e2))


### Chores

* **internal:** exclude mypy from running on tests ([#531](https://github.com/Finch-API/finch-api-python/issues/531)) ([a5ce0e7](https://github.com/Finch-API/finch-api-python/commit/a5ce0e704b29d58eee8d56174c949557d4cd1b74))
* remove now unused `cached-property` dep ([#529](https://github.com/Finch-API/finch-api-python/issues/529)) ([7fdf9b7](https://github.com/Finch-API/finch-api-python/commit/7fdf9b7a507cd9c9a4b35f4af60b63d43f63581f))

## 1.10.1 (2024-11-23)

Full Changelog: [v1.10.0...v1.10.1](https://github.com/Finch-API/finch-api-python/compare/v1.10.0...v1.10.1)

### Chores

* **internal:** fix compat model_dump method when warnings are passed ([#525](https://github.com/Finch-API/finch-api-python/issues/525)) ([6465256](https://github.com/Finch-API/finch-api-python/commit/6465256a5ea41a1d06645fb129fe03237a503ca6))


### Documentation

* add info log level to readme ([#527](https://github.com/Finch-API/finch-api-python/issues/527)) ([28ca9f0](https://github.com/Finch-API/finch-api-python/commit/28ca9f0f4ff5d727e7dbdd1affb6d65a3cf5c030))

## 1.10.0 (2024-11-19)

Full Changelog: [v1.9.0...v1.10.0](https://github.com/Finch-API/finch-api-python/compare/v1.9.0...v1.10.0)

### Features

* **api:** api update ([#523](https://github.com/Finch-API/finch-api-python/issues/523)) ([ca6ca5b](https://github.com/Finch-API/finch-api-python/commit/ca6ca5b0f89596b54f69e73e74b3f88e7669abc1))


### Chores

* rebuild project due to codegen change ([#518](https://github.com/Finch-API/finch-api-python/issues/518)) ([f5dc239](https://github.com/Finch-API/finch-api-python/commit/f5dc23934d7ccb9224addce2cabd5c5a040b0a25))
* rebuild project due to codegen change ([#520](https://github.com/Finch-API/finch-api-python/issues/520)) ([e97a7aa](https://github.com/Finch-API/finch-api-python/commit/e97a7aa920db72359bef30c0be6b3e063c9f5ced))
* rebuild project due to codegen change ([#521](https://github.com/Finch-API/finch-api-python/issues/521)) ([f324a8b](https://github.com/Finch-API/finch-api-python/commit/f324a8bf434f5412c3a357308e81bd83b1a827a1))
* rebuild project due to codegen change ([#522](https://github.com/Finch-API/finch-api-python/issues/522)) ([dff3252](https://github.com/Finch-API/finch-api-python/commit/dff325218e25f5f74bb29338cfa02ef12450ea1a))

## 1.9.0 (2024-11-01)

Full Changelog: [v1.8.0...v1.9.0](https://github.com/Finch-API/finch-api-python/compare/v1.8.0...v1.9.0)

### Features

* **api:** api update ([#515](https://github.com/Finch-API/finch-api-python/issues/515)) ([c240699](https://github.com/Finch-API/finch-api-python/commit/c240699bdac07e0059c1f81f8af305b7bcfaa4ca))

## 1.8.0 (2024-10-23)

Full Changelog: [v1.7.0...v1.8.0](https://github.com/Finch-API/finch-api-python/compare/v1.7.0...v1.8.0)

### Features

* **api:** api update ([#511](https://github.com/Finch-API/finch-api-python/issues/511)) ([fab3cd1](https://github.com/Finch-API/finch-api-python/commit/fab3cd169bc417bb143153dc0b8a56cdb4bf7282))
* **api:** api update ([#513](https://github.com/Finch-API/finch-api-python/issues/513)) ([32e705f](https://github.com/Finch-API/finch-api-python/commit/32e705fd3d78b6c9047aae99bbaa4a79724d2730))

## 1.7.0 (2024-10-03)

Full Changelog: [v1.6.0...v1.7.0](https://github.com/Finch-API/finch-api-python/compare/v1.6.0...v1.7.0)

### Features

* **api:** api update ([#508](https://github.com/Finch-API/finch-api-python/issues/508)) ([9f99841](https://github.com/Finch-API/finch-api-python/commit/9f99841fe0afefaf51c535b145cebdb013d7e6be))

## 1.6.0 (2024-09-25)

Full Changelog: [v1.5.0...v1.6.0](https://github.com/Finch-API/finch-api-python/compare/v1.5.0...v1.6.0)

### Features

* **api:** manual updates ([#503](https://github.com/Finch-API/finch-api-python/issues/503)) ([0fd72d8](https://github.com/Finch-API/finch-api-python/commit/0fd72d872880e93a0f925b5d96166cbba09978d5))
* **api:** manual updates ([#505](https://github.com/Finch-API/finch-api-python/issues/505)) ([5d63f1f](https://github.com/Finch-API/finch-api-python/commit/5d63f1fce9e852260bdbc946fd623ec524bb6dc0))
* **api:** OpenAPI spec update via Stainless API ([#498](https://github.com/Finch-API/finch-api-python/issues/498)) ([1e0e4a1](https://github.com/Finch-API/finch-api-python/commit/1e0e4a19217910c2e91325b5e25fe7c1d3d53be6))
* **client:** send retry count header ([#500](https://github.com/Finch-API/finch-api-python/issues/500)) ([a6a35ea](https://github.com/Finch-API/finch-api-python/commit/a6a35eafaef92bfb88834c4d51fe66f6c604c5f5))


### Bug Fixes

* **client:** handle domains with underscores ([#499](https://github.com/Finch-API/finch-api-python/issues/499)) ([9b3fa1e](https://github.com/Finch-API/finch-api-python/commit/9b3fa1ec8f269762dea5026c202430a8b4a3078a))
* **internal:** update custom code related tests ([b7287e4](https://github.com/Finch-API/finch-api-python/commit/b7287e4843f047248326020ec187b6bb2a5f0334))


### Chores

* **internal:** bump pyright / mypy version ([#497](https://github.com/Finch-API/finch-api-python/issues/497)) ([85749d1](https://github.com/Finch-API/finch-api-python/commit/85749d1c2ddf4ea4984b32ea3723a79ad7cc6e99))
* **internal:** bump ruff ([#496](https://github.com/Finch-API/finch-api-python/issues/496)) ([f1a7d3f](https://github.com/Finch-API/finch-api-python/commit/f1a7d3f788e0202c2094b5e60b089237a765ce5d))
* **internal:** codegen related update ([#493](https://github.com/Finch-API/finch-api-python/issues/493)) ([590d384](https://github.com/Finch-API/finch-api-python/commit/590d38471e5703f6c17385971a9d9cb7e3d6a857))
* **internal:** codegen related update ([#501](https://github.com/Finch-API/finch-api-python/issues/501)) ([ea96424](https://github.com/Finch-API/finch-api-python/commit/ea96424a4169593a26176f02a2440d27719e911e))
* **internal:** codegen related update ([#506](https://github.com/Finch-API/finch-api-python/issues/506)) ([5aff0ca](https://github.com/Finch-API/finch-api-python/commit/5aff0ca1c62ccf162ffcd2e9fe3927eb06622d23))
* **internal:** skip failing tests ([#502](https://github.com/Finch-API/finch-api-python/issues/502)) ([8d25365](https://github.com/Finch-API/finch-api-python/commit/8d253655360633edda36df8551b41355b6d68773))
* **internal:** update pydantic v1 compat helpers ([#504](https://github.com/Finch-API/finch-api-python/issues/504)) ([17ba83b](https://github.com/Finch-API/finch-api-python/commit/17ba83b68ce8d0c20239f0388b6f1f9e42ce42f2))


### Documentation

* update CONTRIBUTING.md ([#495](https://github.com/Finch-API/finch-api-python/issues/495)) ([40d4f67](https://github.com/Finch-API/finch-api-python/commit/40d4f670d89118e1fd7df411ea2b8ecef135988e))

## 1.5.0 (2024-09-03)

Full Changelog: [v1.4.0...v1.5.0](https://github.com/Finch-API/finch-api-python/compare/v1.4.0...v1.5.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#490](https://github.com/Finch-API/finch-api-python/issues/490)) ([e064d98](https://github.com/Finch-API/finch-api-python/commit/e064d98c7aa6c6d9fba1b977d5c97e25df7385d8))

## 1.4.0 (2024-08-30)

Full Changelog: [v1.3.0...v1.4.0](https://github.com/Finch-API/finch-api-python/compare/v1.3.0...v1.4.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#487](https://github.com/Finch-API/finch-api-python/issues/487)) ([7c454f8](https://github.com/Finch-API/finch-api-python/commit/7c454f82cd9dda072cea9c8e350cf23318d68e8e))

## 1.3.0 (2024-08-28)

Full Changelog: [v1.2.2...v1.3.0](https://github.com/Finch-API/finch-api-python/compare/v1.2.2...v1.3.0)

### Features

* chore: update reviewers for new teams ([#484](https://github.com/Finch-API/finch-api-python/issues/484)) ([b0d78df](https://github.com/Finch-API/finch-api-python/commit/b0d78df47b3b5455ee7e4f84616dde2f13414167))

## 1.2.2 (2024-08-20)

Full Changelog: [v1.2.1...v1.2.2](https://github.com/Finch-API/finch-api-python/compare/v1.2.1...v1.2.2)

### Chores

* **ci:** also run pydantic v1 tests ([#482](https://github.com/Finch-API/finch-api-python/issues/482)) ([c5e6131](https://github.com/Finch-API/finch-api-python/commit/c5e6131b3bc85894033bffc2f327bcc114d1b229))
* **client:** fix parsing union responses when non-json is returned ([#480](https://github.com/Finch-API/finch-api-python/issues/480)) ([2665eea](https://github.com/Finch-API/finch-api-python/commit/2665eea2d8d3ae0a795f96e6f36fe1f109bf8f79))

## 1.2.1 (2024-08-19)

Full Changelog: [v1.2.0...v1.2.1](https://github.com/Finch-API/finch-api-python/compare/v1.2.0...v1.2.1)

### Chores

* **internal:** use different 32bit detection method ([#477](https://github.com/Finch-API/finch-api-python/issues/477)) ([a0a62f8](https://github.com/Finch-API/finch-api-python/commit/a0a62f8a825a058aef0e22502b83f148415bbcae))

## 1.2.0 (2024-08-13)

Full Changelog: [v1.1.3...v1.2.0](https://github.com/Finch-API/finch-api-python/compare/v1.1.3...v1.2.0)

### Features

* **api:** update via SDK Studio ([#474](https://github.com/Finch-API/finch-api-python/issues/474)) ([0189d0e](https://github.com/Finch-API/finch-api-python/commit/0189d0e9b824ba5ff55232b1e97c65eaa48059b4))

## 1.1.3 (2024-08-12)

Full Changelog: [v1.1.2...v1.1.3](https://github.com/Finch-API/finch-api-python/compare/v1.1.2...v1.1.3)

### Chores

* **examples:** minor formatting changes ([#472](https://github.com/Finch-API/finch-api-python/issues/472)) ([8a3230e](https://github.com/Finch-API/finch-api-python/commit/8a3230eaa8bf499f3dacd4ad6241d368a1cf81a4))

## 1.1.2 (2024-08-09)

Full Changelog: [v1.1.1...v1.1.2](https://github.com/Finch-API/finch-api-python/compare/v1.1.1...v1.1.2)

### Chores

* **ci:** bump prism mock server version ([#469](https://github.com/Finch-API/finch-api-python/issues/469)) ([70acca0](https://github.com/Finch-API/finch-api-python/commit/70acca07ca015392a2dfd5c4edca59abdadf9eb7))
* **internal:** ensure package is importable in lint cmd ([#471](https://github.com/Finch-API/finch-api-python/issues/471)) ([0a64b8c](https://github.com/Finch-API/finch-api-python/commit/0a64b8c354224c82a92ed75ff98ffe72d9ea7556))

## 1.1.1 (2024-08-08)

Full Changelog: [v1.1.0...v1.1.1](https://github.com/Finch-API/finch-api-python/compare/v1.1.0...v1.1.1)

### Chores

* **internal:** updates ([#467](https://github.com/Finch-API/finch-api-python/issues/467)) ([c6ac7f9](https://github.com/Finch-API/finch-api-python/commit/c6ac7f9ecd8f63c84e5e2ba51dedb5a3f5804053))

## 1.1.0 (2024-08-07)

Full Changelog: [v1.0.0...v1.1.0](https://github.com/Finch-API/finch-api-python/compare/v1.0.0...v1.1.0)

### Features

* **client:** add `retries_taken` to raw response class ([#462](https://github.com/Finch-API/finch-api-python/issues/462)) ([b62b180](https://github.com/Finch-API/finch-api-python/commit/b62b1809ac2c111db20af9b117409a2b4473997e))


### Bug Fixes

* **client:** correctly serialise array body params ([#466](https://github.com/Finch-API/finch-api-python/issues/466)) ([f94c81e](https://github.com/Finch-API/finch-api-python/commit/f94c81e1ffb396afdfbd7635b348adfd586cc038))


### Chores

* **internal:** bump pyright ([#461](https://github.com/Finch-API/finch-api-python/issues/461)) ([113a133](https://github.com/Finch-API/finch-api-python/commit/113a133eedd14d1bd579b710d41a7ea51a75f603))
* **internal:** bump ruff version ([#464](https://github.com/Finch-API/finch-api-python/issues/464)) ([c440bcd](https://github.com/Finch-API/finch-api-python/commit/c440bcde1c636136baa2554b3e8ded69f604afdb))
* **internal:** test updates ([#463](https://github.com/Finch-API/finch-api-python/issues/463)) ([19c58e6](https://github.com/Finch-API/finch-api-python/commit/19c58e6a2b1ec2a4cc3c103e911236a4f10af687))
* **internal:** update pydantic compat helper function ([#465](https://github.com/Finch-API/finch-api-python/issues/465)) ([8656afe](https://github.com/Finch-API/finch-api-python/commit/8656afe878f85412712d85d52aa58068321ff792))
* **internal:** use `TypeAlias` marker for type assignments ([#459](https://github.com/Finch-API/finch-api-python/issues/459)) ([3c0445a](https://github.com/Finch-API/finch-api-python/commit/3c0445a107202b107fec3ee73226f576824d8b40))

## 1.0.0 (2024-08-01)

Full Changelog: [v0.23.1...v1.0.0](https://github.com/Finch-API/finch-api-python/compare/v0.23.1...v1.0.0)

### Chores

* 1.0.0 stable release ([#456](https://github.com/Finch-API/finch-api-python/issues/456)) ([b27d182](https://github.com/Finch-API/finch-api-python/commit/b27d1821848bdd94dcff21f8eef276ac7425194c))
* stainless release ([#458](https://github.com/Finch-API/finch-api-python/issues/458)) ([3185c1f](https://github.com/Finch-API/finch-api-python/commit/3185c1fc30afd1c83aaa2931460eebbf72a4ee1f))

## 0.23.1 (2024-07-29)

Full Changelog: [v0.23.0...v0.23.1](https://github.com/Finch-API/finch-api-python/compare/v0.23.0...v0.23.1)

### Chores

* **internal:** add type construction helper ([#454](https://github.com/Finch-API/finch-api-python/issues/454)) ([c059838](https://github.com/Finch-API/finch-api-python/commit/c059838b36925567cea13220c84c59c2d399513d))

## 0.23.0 (2024-07-26)

Full Changelog: [v0.22.3...v0.23.0](https://github.com/Finch-API/finch-api-python/compare/v0.22.3...v0.23.0)

### Features

* **api:** add 'payment frequencies' and 'pay group ids' to payment model ([#452](https://github.com/Finch-API/finch-api-python/issues/452)) ([8138a65](https://github.com/Finch-API/finch-api-python/commit/8138a657c14025c9df205377699af719118d01f3))

## 0.22.3 (2024-07-24)

Full Changelog: [v0.22.2...v0.22.3](https://github.com/Finch-API/finch-api-python/compare/v0.22.2...v0.22.3)

### Chores

* fix error message import example ([#450](https://github.com/Finch-API/finch-api-python/issues/450)) ([776dba7](https://github.com/Finch-API/finch-api-python/commit/776dba76aec42879f05f1e7e335ecd59a4648a2d))

## 0.22.2 (2024-07-23)

Full Changelog: [v0.22.1...v0.22.2](https://github.com/Finch-API/finch-api-python/compare/v0.22.1...v0.22.2)

### Chores

* **tests:** update prism version ([#448](https://github.com/Finch-API/finch-api-python/issues/448)) ([0b47703](https://github.com/Finch-API/finch-api-python/commit/0b4770381cb78b3f432b356f95e454d490818de5))

## 0.22.1 (2024-07-22)

Full Changelog: [v0.22.0...v0.22.1](https://github.com/Finch-API/finch-api-python/compare/v0.22.0...v0.22.1)

### Documentation

* **readme:** fix example snippet imports ([#446](https://github.com/Finch-API/finch-api-python/issues/446)) ([32d3ebe](https://github.com/Finch-API/finch-api-python/commit/32d3ebecf5aed8168534f11dfdd60c44ad8216b1))

## 0.22.0 (2024-07-19)

Full Changelog: [v0.21.14...v0.22.0](https://github.com/Finch-API/finch-api-python/compare/v0.21.14...v0.22.0)

### ⚠ BREAKING CHANGES

* **api:** authentication method type is an enum, not a plain string ([#442](https://github.com/Finch-API/finch-api-python/issues/442))

### Bug Fixes

* **api:** authentication method type is an enum, not a plain string ([#442](https://github.com/Finch-API/finch-api-python/issues/442)) ([697c5ad](https://github.com/Finch-API/finch-api-python/commit/697c5ad3225d900be6e158bde42cee65f8f498b4))


### Chores

* **ci:** limit release doctor target branches ([#444](https://github.com/Finch-API/finch-api-python/issues/444)) ([b49b944](https://github.com/Finch-API/finch-api-python/commit/b49b9446d1cf1347ff10130bf492798da3999046))
* **docs:** improve docstrings ([#445](https://github.com/Finch-API/finch-api-python/issues/445)) ([0b40655](https://github.com/Finch-API/finch-api-python/commit/0b40655b37f63125a963de3d080326535ae4aba8))

## 0.21.14 (2024-07-18)

Full Changelog: [v0.21.13...v0.21.14](https://github.com/Finch-API/finch-api-python/compare/v0.21.13...v0.21.14)

### Chores

* **docs:** document how to do per-request http client customization ([#440](https://github.com/Finch-API/finch-api-python/issues/440)) ([10b741f](https://github.com/Finch-API/finch-api-python/commit/10b741f8c047da09175cd32d712fd9eb7beb5500))

## 0.21.13 (2024-07-17)

Full Changelog: [v0.21.12...v0.21.13](https://github.com/Finch-API/finch-api-python/compare/v0.21.12...v0.21.13)

### Chores

* **internal:** codegen related update ([#437](https://github.com/Finch-API/finch-api-python/issues/437)) ([1c1c8e7](https://github.com/Finch-API/finch-api-python/commit/1c1c8e72c11be7dc7dc8c04b9c0fe5116607f94e))

## 0.21.12 (2024-07-16)

Full Changelog: [v0.21.11...v0.21.12](https://github.com/Finch-API/finch-api-python/compare/v0.21.11...v0.21.12)

### Bug Fixes

* **api:** remove unused fields ([#432](https://github.com/Finch-API/finch-api-python/issues/432)) ([1d00a32](https://github.com/Finch-API/finch-api-python/commit/1d00a3210dee1aaf3c88334c0acbccbd78b1c48f))


### Chores

* **docs:** minor update to formatting of API link in README ([#434](https://github.com/Finch-API/finch-api-python/issues/434)) ([178f659](https://github.com/Finch-API/finch-api-python/commit/178f659bcd0005c433548fcbc0611c5be5fac464))
* **internal:** update formatting ([#435](https://github.com/Finch-API/finch-api-python/issues/435)) ([ae16b3a](https://github.com/Finch-API/finch-api-python/commit/ae16b3ae58e2fb9c987b553b27214ef64c66706e))
* **internal:** update formatting ([#436](https://github.com/Finch-API/finch-api-python/issues/436)) ([67630b3](https://github.com/Finch-API/finch-api-python/commit/67630b392348670c88b3effdd62b8ad132de8b04))

## 0.21.11 (2024-07-15)

Full Changelog: [v0.21.10...v0.21.11](https://github.com/Finch-API/finch-api-python/compare/v0.21.10...v0.21.11)

### Chores

* **ci:** also run workflows for PRs targeting `next` ([#427](https://github.com/Finch-API/finch-api-python/issues/427)) ([641b850](https://github.com/Finch-API/finch-api-python/commit/641b850a385c8e2ab0c7338b7f8d3f613fda6982))
* **internal:** minor import restructuring ([#429](https://github.com/Finch-API/finch-api-python/issues/429)) ([fa85f33](https://github.com/Finch-API/finch-api-python/commit/fa85f33344ba1a67ec7a3f99e3c93bd7e1db8824))
* **internal:** minor options / compat functions updates ([#431](https://github.com/Finch-API/finch-api-python/issues/431)) ([b74c798](https://github.com/Finch-API/finch-api-python/commit/b74c798cdefef33288ef19bc19d53f2109f372ab))


### Documentation

* **examples:** use named params more ([#430](https://github.com/Finch-API/finch-api-python/issues/430)) ([9186c5f](https://github.com/Finch-API/finch-api-python/commit/9186c5faa7cfe3809cb83a1aa51cd02a43205c95))

## 0.21.10 (2024-07-10)

Full Changelog: [v0.21.9...v0.21.10](https://github.com/Finch-API/finch-api-python/compare/v0.21.9...v0.21.10)

### Chores

* **internal:** update mypy ([#425](https://github.com/Finch-API/finch-api-python/issues/425)) ([d5118a4](https://github.com/Finch-API/finch-api-python/commit/d5118a4afc8279553b33af0f9a200a3e988a13d2))

## 0.21.9 (2024-07-10)

Full Changelog: [v0.21.8...v0.21.9](https://github.com/Finch-API/finch-api-python/compare/v0.21.8...v0.21.9)

### Chores

* **internal:** add helper function ([#424](https://github.com/Finch-API/finch-api-python/issues/424)) ([a9a6206](https://github.com/Finch-API/finch-api-python/commit/a9a6206a74181a3d04fad5bcadf872c88ac4d13a))
* **internal:** minor request options handling changes ([#422](https://github.com/Finch-API/finch-api-python/issues/422)) ([ed15e98](https://github.com/Finch-API/finch-api-python/commit/ed15e9847c8f2d5388526aa89847f5bed646e7bc))

## 0.21.8 (2024-07-03)

Full Changelog: [v0.21.7...v0.21.8](https://github.com/Finch-API/finch-api-python/compare/v0.21.7...v0.21.8)

### Chores

* **ci:** update rye to v0.35.0 ([#420](https://github.com/Finch-API/finch-api-python/issues/420)) ([710444f](https://github.com/Finch-API/finch-api-python/commit/710444f9056fe1bfa3b1e6794dc13353c943a4d0))

## 0.21.7 (2024-07-02)

Full Changelog: [v0.21.6...v0.21.7](https://github.com/Finch-API/finch-api-python/compare/v0.21.6...v0.21.7)

### Bug Fixes

* **client:** always respect content-type multipart/form-data if provided ([#419](https://github.com/Finch-API/finch-api-python/issues/419)) ([08fabf4](https://github.com/Finch-API/finch-api-python/commit/08fabf4afe9e7e57624de9a98de740c45e927958))


### Chores

* **internal:** add helper method for constructing `BaseModel`s ([#418](https://github.com/Finch-API/finch-api-python/issues/418)) ([677ce86](https://github.com/Finch-API/finch-api-python/commit/677ce8617bcaae6835680360cbc1335b9c193a7a))
* **internal:** add rich as a dev dependency ([#415](https://github.com/Finch-API/finch-api-python/issues/415)) ([ce1979c](https://github.com/Finch-API/finch-api-python/commit/ce1979cc0c2e7d02283c32802962cb2d83aa6b6c))
* sync openapi spec ([#417](https://github.com/Finch-API/finch-api-python/issues/417)) ([a04f3d8](https://github.com/Finch-API/finch-api-python/commit/a04f3d8bda7735f35a6233a948896a56d0a94151))

## 0.21.6 (2024-06-28)

Full Changelog: [v0.21.5...v0.21.6](https://github.com/Finch-API/finch-api-python/compare/v0.21.5...v0.21.6)

### Chores

* gitignore test server logs ([#413](https://github.com/Finch-API/finch-api-python/issues/413)) ([45b7776](https://github.com/Finch-API/finch-api-python/commit/45b7776d5824c99433a109ef39b600460b297e3e))

## 0.21.5 (2024-06-28)

Full Changelog: [v0.21.4...v0.21.5](https://github.com/Finch-API/finch-api-python/compare/v0.21.4...v0.21.5)

### Bug Fixes

* **build:** include more files in sdist builds ([#409](https://github.com/Finch-API/finch-api-python/issues/409)) ([1508b49](https://github.com/Finch-API/finch-api-python/commit/1508b49756620d8fda71886beb750bc0bdc05d89))


### Chores

* **deps:** bump anyio to v4.4.0 ([#411](https://github.com/Finch-API/finch-api-python/issues/411)) ([45c5047](https://github.com/Finch-API/finch-api-python/commit/45c50471351af8213f414d60c269fbf3e2b4e4bd))
* **internal:** add reflection helper function ([#412](https://github.com/Finch-API/finch-api-python/issues/412)) ([1e84873](https://github.com/Finch-API/finch-api-python/commit/1e848737d7505b57702604b8e95c3a8c85c75bc9))

## 0.21.4 (2024-06-26)

Full Changelog: [v0.21.3...v0.21.4](https://github.com/Finch-API/finch-api-python/compare/v0.21.3...v0.21.4)

### Bug Fixes

* **docs:** fix link to advanced python httpx docs ([#406](https://github.com/Finch-API/finch-api-python/issues/406)) ([a14561d](https://github.com/Finch-API/finch-api-python/commit/a14561d3f9dff785f34f4bc7dedca1b8164fe59a))
* temporarily patch upstream version to fix broken release flow ([#408](https://github.com/Finch-API/finch-api-python/issues/408)) ([ab45400](https://github.com/Finch-API/finch-api-python/commit/ab45400b27020f5caf99e080def96c0e4daca85f))

## 0.21.3 (2024-06-19)

Full Changelog: [v0.21.2...v0.21.3](https://github.com/Finch-API/finch-api-python/compare/v0.21.2...v0.21.3)

### Bug Fixes

* **client/async:** avoid blocking io call for platform headers ([#404](https://github.com/Finch-API/finch-api-python/issues/404)) ([8641632](https://github.com/Finch-API/finch-api-python/commit/86416328f3f6946815f1e91c03f5f54e76c9af30))

## 0.21.2 (2024-06-17)

Full Changelog: [v0.21.1...v0.21.2](https://github.com/Finch-API/finch-api-python/compare/v0.21.1...v0.21.2)

### Chores

* **internal:** add a `default_query` method ([#402](https://github.com/Finch-API/finch-api-python/issues/402)) ([2afe0c6](https://github.com/Finch-API/finch-api-python/commit/2afe0c61507c7813f1b5479d209f5c52f21b5885))

## 0.21.1 (2024-06-07)

Full Changelog: [v0.21.0...v0.21.1](https://github.com/Finch-API/finch-api-python/compare/v0.21.0...v0.21.1)

### Bug Fixes

* rename pay groups endpoint ([#400](https://github.com/Finch-API/finch-api-python/issues/400)) ([d653576](https://github.com/Finch-API/finch-api-python/commit/d653576e36c09c9f376add89c11fbf188abb3fdc))

## 0.21.0 (2024-06-06)

Full Changelog: [v0.20.10...v0.21.0](https://github.com/Finch-API/finch-api-python/compare/v0.20.10...v0.21.0)

### Features

* **api:** updates ([#398](https://github.com/Finch-API/finch-api-python/issues/398)) ([4346b67](https://github.com/Finch-API/finch-api-python/commit/4346b67da1382b459c3c41f2ca896a0b4a269d7e))

## 0.20.10 (2024-05-28)

Full Changelog: [v0.20.9...v0.20.10](https://github.com/Finch-API/finch-api-python/compare/v0.20.9...v0.20.10)

### Chores

* add missing __all__ definitions ([8bd378e](https://github.com/Finch-API/finch-api-python/commit/8bd378e3aca65a94c9cff2d138bfbdc046806c14))
* **internal:** update bootstrap script ([#397](https://github.com/Finch-API/finch-api-python/issues/397)) ([c0f4cef](https://github.com/Finch-API/finch-api-python/commit/c0f4cef730a53921e47c65bbd2f7fff68f8ec247))

## 0.20.9 (2024-05-24)

Full Changelog: [v0.20.8...v0.20.9](https://github.com/Finch-API/finch-api-python/compare/v0.20.8...v0.20.9)

### Chores

* **ci:** update rye install location ([#389](https://github.com/Finch-API/finch-api-python/issues/389)) ([60cb43d](https://github.com/Finch-API/finch-api-python/commit/60cb43d309d500a4cf5e3b709a2211b467ca2670))
* **ci:** update rye install location ([#391](https://github.com/Finch-API/finch-api-python/issues/391)) ([0d87713](https://github.com/Finch-API/finch-api-python/commit/0d87713a061143bdd42ce2445c43352dfc6c027f))
* **internal:** bump pyright ([#393](https://github.com/Finch-API/finch-api-python/issues/393)) ([44e4df5](https://github.com/Finch-API/finch-api-python/commit/44e4df57a6096177f1538d185ad045391b24f0be))
* **tests:** example client_id ([#392](https://github.com/Finch-API/finch-api-python/issues/392)) ([d4d0d9d](https://github.com/Finch-API/finch-api-python/commit/d4d0d9d753964820ebeeefe75ab121492a946c16))


### Documentation

* **contributing:** update references to rye-up.com ([#394](https://github.com/Finch-API/finch-api-python/issues/394)) ([a4a6db6](https://github.com/Finch-API/finch-api-python/commit/a4a6db65095bb0de34a810017da741ca7c337d28))

## 0.20.8 (2024-05-17)

Full Changelog: [v0.20.7...v0.20.8](https://github.com/Finch-API/finch-api-python/compare/v0.20.7...v0.20.8)

### Chores

* **internal:** minor formatting changes ([#385](https://github.com/Finch-API/finch-api-python/issues/385)) ([e37920b](https://github.com/Finch-API/finch-api-python/commit/e37920b87a1d906a4df0b6cdf38a1ca29c04a9d0))
* **internal:** resolve spec formatting issue ([#388](https://github.com/Finch-API/finch-api-python/issues/388)) ([aab9507](https://github.com/Finch-API/finch-api-python/commit/aab9507ab67f3d208c1f5c920be553f000629ab6))
* **tests:** update some example values ([#387](https://github.com/Finch-API/finch-api-python/issues/387)) ([2a258bf](https://github.com/Finch-API/finch-api-python/commit/2a258bfbbf778a399e30924531e36fc7106de611))

## 0.20.7 (2024-05-14)

Full Changelog: [v0.20.6...v0.20.7](https://github.com/Finch-API/finch-api-python/compare/v0.20.6...v0.20.7)

### Chores

* **internal:** add slightly better logging to scripts ([#383](https://github.com/Finch-API/finch-api-python/issues/383)) ([4c8a883](https://github.com/Finch-API/finch-api-python/commit/4c8a8837677f736d670ae614c3bc99756bcbafd7))

## 0.20.6 (2024-05-14)

Full Changelog: [v0.20.5...v0.20.6](https://github.com/Finch-API/finch-api-python/compare/v0.20.5...v0.20.6)

### Bug Fixes

* **api:** correct authentication methods type ([#381](https://github.com/Finch-API/finch-api-python/issues/381)) ([bcf80af](https://github.com/Finch-API/finch-api-python/commit/bcf80af518349e89c56f99ce70392e8c4ec8d6f0))


### Chores

* **internal:** bump pydantic dependency ([#379](https://github.com/Finch-API/finch-api-python/issues/379)) ([fa53eb7](https://github.com/Finch-API/finch-api-python/commit/fa53eb76a06a88d4b007116c7794c0693438f784))
* **internal:** minor updates ([#377](https://github.com/Finch-API/finch-api-python/issues/377)) ([f2f1236](https://github.com/Finch-API/finch-api-python/commit/f2f12364794b7da31f2cb80b395d36a80fa03ca3))
* **tests:** update client ID example value ([#382](https://github.com/Finch-API/finch-api-python/issues/382)) ([56b9ec4](https://github.com/Finch-API/finch-api-python/commit/56b9ec415fed15123503ce1819d996d13813bb36))

## 0.20.5 (2024-05-10)

Full Changelog: [v0.20.4...v0.20.5](https://github.com/Finch-API/finch-api-python/compare/v0.20.4...v0.20.5)

### Chores

* **docs:** add SECURITY.md ([#373](https://github.com/Finch-API/finch-api-python/issues/373)) ([e171ffc](https://github.com/Finch-API/finch-api-python/commit/e171ffc106ee99da6fc9d21ea6546ab9caaae55e))

## 0.20.4 (2024-05-03)

Full Changelog: [v0.20.3...v0.20.4](https://github.com/Finch-API/finch-api-python/compare/v0.20.3...v0.20.4)

### Documentation

* **readme:** fix misleading timeout example value ([#370](https://github.com/Finch-API/finch-api-python/issues/370)) ([5dee4bb](https://github.com/Finch-API/finch-api-python/commit/5dee4bbae722e750bc08a221f9332f82be5ef801))

## 0.20.3 (2024-05-01)

Full Changelog: [v0.20.2...v0.20.3](https://github.com/Finch-API/finch-api-python/compare/v0.20.2...v0.20.3)

### Bug Fixes

* **docs:** doc improvements ([#359](https://github.com/Finch-API/finch-api-python/issues/359)) ([5fe6e56](https://github.com/Finch-API/finch-api-python/commit/5fe6e56f670aa7e528171f567fbf8e6c2aa6a7e5))


### Chores

* **client:** log response headers in debug mode ([#366](https://github.com/Finch-API/finch-api-python/issues/366)) ([5dcc0e5](https://github.com/Finch-API/finch-api-python/commit/5dcc0e5d62b6f334ca73c401dd4ce5e21dcb2d96))
* **internal:** add link to openapi spec ([#367](https://github.com/Finch-API/finch-api-python/issues/367)) ([378727a](https://github.com/Finch-API/finch-api-python/commit/378727a8d21c89384d82a99dfcf64ac0091fcd84))
* **internal:** add scripts/test, scripts/mock and add ci job ([#368](https://github.com/Finch-API/finch-api-python/issues/368)) ([ff132d5](https://github.com/Finch-API/finch-api-python/commit/ff132d5dca28c4910c6eaa9f6484d93b770bbffd))
* **internal:** bump mock server version to ~5.8.0 ([#369](https://github.com/Finch-API/finch-api-python/issues/369)) ([ad0b12e](https://github.com/Finch-API/finch-api-python/commit/ad0b12e37c5c05876cae92cf474a5fd70ad52689))
* **internal:** minor reformatting ([#365](https://github.com/Finch-API/finch-api-python/issues/365)) ([a7253ed](https://github.com/Finch-API/finch-api-python/commit/a7253edc76bad52f14d2c1f0fb876077b30128a9))
* **internal:** reformat imports ([#364](https://github.com/Finch-API/finch-api-python/issues/364)) ([62a5f98](https://github.com/Finch-API/finch-api-python/commit/62a5f983d0b099535ba06cb9f1ee2a9490d98314))
* **internal:** update test helper function ([#362](https://github.com/Finch-API/finch-api-python/issues/362)) ([5f9f330](https://github.com/Finch-API/finch-api-python/commit/5f9f330d00a95e390aa1f327afad354d97f0c52d))
* **internal:** use actions/checkout@v4 for codeflow ([#361](https://github.com/Finch-API/finch-api-python/issues/361)) ([278962a](https://github.com/Finch-API/finch-api-python/commit/278962a5e7a278b46c309fbc3a003568d7938ab6))


### Documentation

* clarify behavior around employee_size ([#363](https://github.com/Finch-API/finch-api-python/issues/363)) ([f10523a](https://github.com/Finch-API/finch-api-python/commit/f10523a9fd09d306bc8405eea73311da8a9d8a3e))

## 0.20.2 (2024-04-23)

Full Changelog: [v0.20.1...v0.20.2](https://github.com/Finch-API/finch-api-python/compare/v0.20.1...v0.20.2)

### Chores

* **internal:** restructure imports ([#356](https://github.com/Finch-API/finch-api-python/issues/356)) ([a80c101](https://github.com/Finch-API/finch-api-python/commit/a80c101fd90ee058d822cf5e43fe45bad8306737))
* rename resource types ([#358](https://github.com/Finch-API/finch-api-python/issues/358)) ([d6c394c](https://github.com/Finch-API/finch-api-python/commit/d6c394cd79712aaec50755f382705743a3082b2c))

## 0.20.1 (2024-04-18)

Full Changelog: [v0.20.0...v0.20.1](https://github.com/Finch-API/finch-api-python/compare/v0.20.0...v0.20.1)

### Chores

* **internal:** add lru_cache helper function ([#352](https://github.com/Finch-API/finch-api-python/issues/352)) ([2856451](https://github.com/Finch-API/finch-api-python/commit/2856451e956fa7bd70ddc9ff58cd1c7dba01f616))
* **internal:** ban usage of lru_cache ([#354](https://github.com/Finch-API/finch-api-python/issues/354)) ([d909f7d](https://github.com/Finch-API/finch-api-python/commit/d909f7dd0dba483a4ce1fd4dbd842a5649091f99))
* **internal:** bump pyright to 1.1.359 ([#355](https://github.com/Finch-API/finch-api-python/issues/355)) ([a489290](https://github.com/Finch-API/finch-api-python/commit/a489290f45562abf37ec58e01c911ab8c76dcf11))

## 0.20.0 (2024-04-12)

Full Changelog: [v0.19.1...v0.20.0](https://github.com/Finch-API/finch-api-python/compare/v0.19.1...v0.20.0)

### Features

* **api:** updates ([#349](https://github.com/Finch-API/finch-api-python/issues/349)) ([c996e4a](https://github.com/Finch-API/finch-api-python/commit/c996e4a6a729b149805e630eeedec6fe29bea09c))


### Chores

* **internal:** formatting ([#351](https://github.com/Finch-API/finch-api-python/issues/351)) ([5a521ad](https://github.com/Finch-API/finch-api-python/commit/5a521ad9b2fe7d758e981bcec18f6bc569a2739a))

## 0.19.1 (2024-04-10)

Full Changelog: [v0.19.0...v0.19.1](https://github.com/Finch-API/finch-api-python/compare/v0.19.0...v0.19.1)

### Chores

* fix typo ([#347](https://github.com/Finch-API/finch-api-python/issues/347)) ([496db14](https://github.com/Finch-API/finch-api-python/commit/496db14f4bb8bfaf2e91f557a68d08b3139bc74d))

## 0.19.0 (2024-04-09)

Full Changelog: [v0.18.0...v0.19.0](https://github.com/Finch-API/finch-api-python/compare/v0.18.0...v0.19.0)

### Features

* **api:** updates ([#346](https://github.com/Finch-API/finch-api-python/issues/346)) ([bce68bb](https://github.com/Finch-API/finch-api-python/commit/bce68bb11d184729df48387e789482bd812afb9d))
* **models:** add to_dict & to_json helper methods ([#344](https://github.com/Finch-API/finch-api-python/issues/344)) ([9734174](https://github.com/Finch-API/finch-api-python/commit/9734174c4abd80bc2a47300e98d6556aabc0319a))

## 0.18.0 (2024-04-08)

Full Changelog: [v0.17.1...v0.18.0](https://github.com/Finch-API/finch-api-python/compare/v0.17.1...v0.18.0)

### Features

* **client:** add DefaultHttpxClient and DefaultAsyncHttpxClient ([#342](https://github.com/Finch-API/finch-api-python/issues/342)) ([399b634](https://github.com/Finch-API/finch-api-python/commit/399b634a14156f5d6cba68ed3cc74f49edf1920c))

## 0.17.1 (2024-04-04)

Full Changelog: [v0.17.0...v0.17.1](https://github.com/Finch-API/finch-api-python/compare/v0.17.0...v0.17.1)

### Chores

* **api:** improve descriptions ([#341](https://github.com/Finch-API/finch-api-python/issues/341)) ([43c477f](https://github.com/Finch-API/finch-api-python/commit/43c477f4da8e71a6b28598993dd15b8557017641))
* **client:** validate that max_retries is not None ([#337](https://github.com/Finch-API/finch-api-python/issues/337)) ([6558aeb](https://github.com/Finch-API/finch-api-python/commit/6558aebd5ea0c2716a5e321787e24420dd8f203a))
* **internal:** defer model build for import latency ([#339](https://github.com/Finch-API/finch-api-python/issues/339)) ([8e383bc](https://github.com/Finch-API/finch-api-python/commit/8e383bc6893f3344256368c0de28b55f385a09d2))
* **internal:** streaming updates ([#340](https://github.com/Finch-API/finch-api-python/issues/340)) ([71fca9d](https://github.com/Finch-API/finch-api-python/commit/71fca9d60e40b63ff14df78f4a0cbccaaa5fff18))

## 0.17.0 (2024-03-29)

Full Changelog: [v0.16.8...v0.17.0](https://github.com/Finch-API/finch-api-python/compare/v0.16.8...v0.17.0)

### Features

* **package:** export default constants ([#334](https://github.com/Finch-API/finch-api-python/issues/334)) ([6ee4799](https://github.com/Finch-API/finch-api-python/commit/6ee479969a3ac25ed98d5e93bbcacf58d1171529))


### Bug Fixes

* **project:** use absolute github links on PyPi ([#335](https://github.com/Finch-API/finch-api-python/issues/335)) ([f44d11c](https://github.com/Finch-API/finch-api-python/commit/f44d11caf7c2869470d941025083e29b6104ef21))
* revert regression with 3.7 support ([#332](https://github.com/Finch-API/finch-api-python/issues/332)) ([da0031c](https://github.com/Finch-API/finch-api-python/commit/da0031cd66a123f339a65ad63a731e97ad65383f))


### Performance Improvements

* cache TypeAdapters ([#324](https://github.com/Finch-API/finch-api-python/issues/324)) ([3bd22fe](https://github.com/Finch-API/finch-api-python/commit/3bd22fe8a9fe02f2700ac0b6387b00575cddc444))


### Chores

* **internal:** formatting change ([#330](https://github.com/Finch-API/finch-api-python/issues/330)) ([6b8829f](https://github.com/Finch-API/finch-api-python/commit/6b8829f4999a3e243d63f45126000b5ad2a6b9ef))
* **internal:** loosen input type for util function ([#328](https://github.com/Finch-API/finch-api-python/issues/328)) ([3fdcf2e](https://github.com/Finch-API/finch-api-python/commit/3fdcf2e89f9ba3ef341e0402d3cfd528ad568af5))
* **internal:** update generated pragma comment ([#327](https://github.com/Finch-API/finch-api-python/issues/327)) ([269569f](https://github.com/Finch-API/finch-api-python/commit/269569fdca6c03dc8202dab0b20e00c099020d65))
* revert temporary commit ([7961a22](https://github.com/Finch-API/finch-api-python/commit/7961a22b10e052807d02fd09c9ae7d07c30391af))
* temporary commit ([#333](https://github.com/Finch-API/finch-api-python/issues/333)) ([5e42474](https://github.com/Finch-API/finch-api-python/commit/5e42474c6a00a6ec3e8a11db753ffbecb6e9a1e3))


### Documentation

* **contributing:** fix typo ([#331](https://github.com/Finch-API/finch-api-python/issues/331)) ([15c71d5](https://github.com/Finch-API/finch-api-python/commit/15c71d5bc77fda5bb4b2f7aec53c75f49987ae3b))
* fix typo in CONTRIBUTING.md ([#326](https://github.com/Finch-API/finch-api-python/issues/326)) ([98ba71b](https://github.com/Finch-API/finch-api-python/commit/98ba71b32ab2eaa1564b0fbab85cb2de9a0ea421))
* **readme:** document how to make undocumented requests ([#329](https://github.com/Finch-API/finch-api-python/issues/329)) ([55bf27d](https://github.com/Finch-API/finch-api-python/commit/55bf27d677d81c1272b148ec37fdac8b5dd4fc68))

## 0.16.8 (2024-03-11)

Full Changelog: [v0.16.7...v0.16.8](https://github.com/Finch-API/finch-api-python/compare/v0.16.7...v0.16.8)

### Chores

* **internal:** improve deserialisation of discriminated unions ([#322](https://github.com/Finch-API/finch-api-python/issues/322)) ([9b37a82](https://github.com/Finch-API/finch-api-python/commit/9b37a82bf3c2d74d0bd848ea642d979af4965bd2))

## 0.16.7 (2024-03-08)

Full Changelog: [v0.16.6...v0.16.7](https://github.com/Finch-API/finch-api-python/compare/v0.16.6...v0.16.7)

### Chores

* export NOT_GIVEN sentinel value ([#321](https://github.com/Finch-API/finch-api-python/issues/321)) ([3091f44](https://github.com/Finch-API/finch-api-python/commit/3091f4411fe93b70ae8b2dcdeca9dae9f35b46ce))
* **internal:** bump pyright ([#318](https://github.com/Finch-API/finch-api-python/issues/318)) ([0822881](https://github.com/Finch-API/finch-api-python/commit/082288138c7216f8ed7c4d499109201cf3aa626a))
* **internal:** support parsing Annotated types ([#320](https://github.com/Finch-API/finch-api-python/issues/320)) ([6d2c896](https://github.com/Finch-API/finch-api-python/commit/6d2c896094ebcaf5a95a78d5d50bfe6094cc7305))

## 0.16.6 (2024-03-06)

Full Changelog: [v0.16.5...v0.16.6](https://github.com/Finch-API/finch-api-python/compare/v0.16.5...v0.16.6)

### Chores

* **internal:** add core support for deserializing into number response ([#317](https://github.com/Finch-API/finch-api-python/issues/317)) ([f5f006a](https://github.com/Finch-API/finch-api-python/commit/f5f006ab750076ed55bd67dd9dc2041fb56e5a7c))


### Documentation

* deprecate old access token getter ([#315](https://github.com/Finch-API/finch-api-python/issues/315)) ([1abb098](https://github.com/Finch-API/finch-api-python/commit/1abb09833e57811ac46d695c6b4e5b291bdeb473))

## 0.16.5 (2024-03-05)

Full Changelog: [v0.16.4...v0.16.5](https://github.com/Finch-API/finch-api-python/compare/v0.16.4...v0.16.5)

### Chores

* remove internal-only field ([#313](https://github.com/Finch-API/finch-api-python/issues/313)) ([6795335](https://github.com/Finch-API/finch-api-python/commit/6795335eace57d73fcf212ce7d15e79571e66ff9))

## 0.16.4 (2024-03-05)

Full Changelog: [v0.16.3...v0.16.4](https://github.com/Finch-API/finch-api-python/compare/v0.16.3...v0.16.4)

### Chores

* **client:** improve error message for invalid http_client argument ([#311](https://github.com/Finch-API/finch-api-python/issues/311)) ([905dffb](https://github.com/Finch-API/finch-api-python/commit/905dffb853739254ac57b197e96ec9a66b61c330))

## 0.16.3 (2024-03-04)

Full Changelog: [v0.16.2...v0.16.3](https://github.com/Finch-API/finch-api-python/compare/v0.16.2...v0.16.3)

### Documentation

* update some doc strings ([#309](https://github.com/Finch-API/finch-api-python/issues/309)) ([4997a5a](https://github.com/Finch-API/finch-api-python/commit/4997a5ae4b8c4934cab2f1eb4be939d829544b76))

## 0.16.2 (2024-03-04)

Full Changelog: [v0.16.1...v0.16.2](https://github.com/Finch-API/finch-api-python/compare/v0.16.1...v0.16.2)

### Chores

* update some doc strings ([#307](https://github.com/Finch-API/finch-api-python/issues/307)) ([3b0c11a](https://github.com/Finch-API/finch-api-python/commit/3b0c11af91621c599313e40bdb172dd9ad194ade))

## 0.16.1 (2024-03-04)

Full Changelog: [v0.16.0...v0.16.1](https://github.com/Finch-API/finch-api-python/compare/v0.16.0...v0.16.1)

### Chores

* **internal:** split up transforms into sync / async ([#304](https://github.com/Finch-API/finch-api-python/issues/304)) ([665c4de](https://github.com/Finch-API/finch-api-python/commit/665c4de271703a90b063ce955992d1c74fcca832))
* **internal:** support more input types ([#306](https://github.com/Finch-API/finch-api-python/issues/306)) ([5c3f635](https://github.com/Finch-API/finch-api-python/commit/5c3f6355d8595517b16f2da8e82a71dea7a0e130))

## 0.16.0 (2024-03-01)

Full Changelog: [v0.15.0...v0.16.0](https://github.com/Finch-API/finch-api-python/compare/v0.15.0...v0.16.0)

### Features

* **api:** make redirect_uri optional ([#298](https://github.com/Finch-API/finch-api-python/issues/298)) ([8d42399](https://github.com/Finch-API/finch-api-python/commit/8d42399f838fc6274053977c4b648db181199bdf))


### Chores

* **client:** use anyio.sleep instead of asyncio.sleep ([#300](https://github.com/Finch-API/finch-api-python/issues/300)) ([3af8e4c](https://github.com/Finch-API/finch-api-python/commit/3af8e4ca2391a818c4bfafa9d7e0efbf7a7b0d67))
* **docs:** mention install from git repo ([#303](https://github.com/Finch-API/finch-api-python/issues/303)) ([f4b2c3c](https://github.com/Finch-API/finch-api-python/commit/f4b2c3c217c226db6af3a8dd11892ae2a95efac6))
* **internal:** bump pyright ([#299](https://github.com/Finch-API/finch-api-python/issues/299)) ([75e91f6](https://github.com/Finch-API/finch-api-python/commit/75e91f636e11472f298ed8796f318b97a15338cc))
* **internal:** minor core client restructuring ([#301](https://github.com/Finch-API/finch-api-python/issues/301)) ([b2552a1](https://github.com/Finch-API/finch-api-python/commit/b2552a162373430d773de362982538a0b268dd1f))
* **internal:** update deps ([#296](https://github.com/Finch-API/finch-api-python/issues/296)) ([6e94884](https://github.com/Finch-API/finch-api-python/commit/6e94884a9a9051c17d7c38686fcc182f48d5d805))


### Documentation

* **contributing:** improve wording ([#302](https://github.com/Finch-API/finch-api-python/issues/302)) ([46c5cba](https://github.com/Finch-API/finch-api-python/commit/46c5cba7021ca9af3dc0a741c72b3530c4be74f4))

## 0.15.0 (2024-02-20)

Full Changelog: [v0.14.2...v0.15.0](https://github.com/Finch-API/finch-api-python/compare/v0.14.2...v0.15.0)

### Features

* **api:** create new sandbox job ([#293](https://github.com/Finch-API/finch-api-python/issues/293)) ([ed50140](https://github.com/Finch-API/finch-api-python/commit/ed5014018543309e4995b1b2f468f8bf3a59c187))


### Chores

* **internal:** bump rye to v0.24.0 ([#295](https://github.com/Finch-API/finch-api-python/issues/295)) ([341bc81](https://github.com/Finch-API/finch-api-python/commit/341bc814ed5af19ce2b19bf378f94698b09cac30))

## 0.14.2 (2024-02-15)

Full Changelog: [v0.14.1...v0.14.2](https://github.com/Finch-API/finch-api-python/compare/v0.14.1...v0.14.2)

### Chores

* **internal:** refactor release environment script ([#290](https://github.com/Finch-API/finch-api-python/issues/290)) ([006786a](https://github.com/Finch-API/finch-api-python/commit/006786ae6ca1daf077a3b60d1c8b0d543041f374))

## 0.14.1 (2024-02-08)

Full Changelog: [v0.14.0...v0.14.1](https://github.com/Finch-API/finch-api-python/compare/v0.14.0...v0.14.1)

### Bug Fixes

* prevent crash when platform.architecture() is not allowed ([#283](https://github.com/Finch-API/finch-api-python/issues/283)) ([ca5cf4c](https://github.com/Finch-API/finch-api-python/commit/ca5cf4c518e5899ab820f8082dc88f5d2dc7760e))
* **types:** loosen most List params types to Iterable ([#288](https://github.com/Finch-API/finch-api-python/issues/288)) ([ed26c31](https://github.com/Finch-API/finch-api-python/commit/ed26c3167b8d3c5a1abca38beece3290e88a2940))


### Chores

* **internal:** add lint command ([#286](https://github.com/Finch-API/finch-api-python/issues/286)) ([0e6398c](https://github.com/Finch-API/finch-api-python/commit/0e6398ca1c2f07eca8b2c981df8575cbff11af2c))
* **internal:** minor pagination restructuring ([#287](https://github.com/Finch-API/finch-api-python/issues/287)) ([440f9ba](https://github.com/Finch-API/finch-api-python/commit/440f9ba1b648a2496c105f9e95c3e46c2df8b701))
* **internal:** support serialising iterable types ([#285](https://github.com/Finch-API/finch-api-python/issues/285)) ([759e3ef](https://github.com/Finch-API/finch-api-python/commit/759e3ef888c39319e60f9296cc22ef560583533c))


### Documentation

* add CONTRIBUTING.md ([#289](https://github.com/Finch-API/finch-api-python/issues/289)) ([7b48637](https://github.com/Finch-API/finch-api-python/commit/7b48637c23f509840ba1dcc7a56b5002cc0e7679))

## 0.14.0 (2024-02-02)

Full Changelog: [v0.13.0...v0.14.0](https://github.com/Finch-API/finch-api-python/compare/v0.13.0...v0.14.0)

### Features

* **api:** create access token reads client opts if not provided ([#281](https://github.com/Finch-API/finch-api-python/issues/281)) ([ee9b890](https://github.com/Finch-API/finch-api-python/commit/ee9b8901448dc5bc6cb3d45312e3a69747766e4d))


### Chores

* **interal:** make link to api.md relative ([#282](https://github.com/Finch-API/finch-api-python/issues/282)) ([73dc78b](https://github.com/Finch-API/finch-api-python/commit/73dc78bea0ed2847d5bb19f229ffcfcaa9368af2))
* **internal:** support pre-release versioning ([#279](https://github.com/Finch-API/finch-api-python/issues/279)) ([9700447](https://github.com/Finch-API/finch-api-python/commit/970044799cf5e05f7ea51e2b4cc98041eca8e129))

## 0.13.0 (2024-01-30)

Full Changelog: [v0.12.0...v0.13.0](https://github.com/Finch-API/finch-api-python/compare/v0.12.0...v0.13.0)

### Features

* **api:** add employer_contributions field ([#270](https://github.com/Finch-API/finch-api-python/issues/270)) ([f1d513b](https://github.com/Finch-API/finch-api-python/commit/f1d513bb0883aca5ced29e4a59b44542abb680ad))
* **client:** add support for streaming raw responses ([#261](https://github.com/Finch-API/finch-api-python/issues/261)) ([60bc727](https://github.com/Finch-API/finch-api-python/commit/60bc727188ed804cb48bfc2fc24d26da4d79a27c))
* **client:** enable follow redirects by default ([#273](https://github.com/Finch-API/finch-api-python/issues/273)) ([72b922e](https://github.com/Finch-API/finch-api-python/commit/72b922ea3c73eb7a6d12b6634a6b7b265be4f692))
* **client:** support parsing custom response types ([#277](https://github.com/Finch-API/finch-api-python/issues/277)) ([c36ff77](https://github.com/Finch-API/finch-api-python/commit/c36ff776522876c4688a205869a3e22e7aa6c976))


### Bug Fixes

* **api:** fix authentication_type enum ([#276](https://github.com/Finch-API/finch-api-python/issues/276)) ([85c0e90](https://github.com/Finch-API/finch-api-python/commit/85c0e90321b1f30868476fd2f4ae368cde5135bc))
* **api:** update `employer_size` parameter to `employee_size` ([#278](https://github.com/Finch-API/finch-api-python/issues/278)) ([526eeab](https://github.com/Finch-API/finch-api-python/commit/526eeab21a6101d0e96f7cdabec0ce3edf621812))
* **client:** ensure path params are non-empty ([#263](https://github.com/Finch-API/finch-api-python/issues/263)) ([c969f5b](https://github.com/Finch-API/finch-api-python/commit/c969f5b39878d410514728489a19725eba9fefaa))


### Chores

* add write_to_file binary helper method ([#265](https://github.com/Finch-API/finch-api-python/issues/265)) ([152fafc](https://github.com/Finch-API/finch-api-python/commit/152fafc6f7931407bd9669b1cca01b50ab381624))
* **ci:** rely on Stainless GitHub App for releases ([#269](https://github.com/Finch-API/finch-api-python/issues/269)) ([864900e](https://github.com/Finch-API/finch-api-python/commit/864900e0e66bbc997a2bbcd42b2ebd99a2f6a782))
* **internal:** add internal helpers ([#272](https://github.com/Finch-API/finch-api-python/issues/272)) ([c377864](https://github.com/Finch-API/finch-api-python/commit/c37786436fcb348933c7b186d9e2e4cd953e1dee))
* **internal:** enable ruff type checking misuse lint rule ([#275](https://github.com/Finch-API/finch-api-python/issues/275)) ([7c8a13b](https://github.com/Finch-API/finch-api-python/commit/7c8a13bfe250c150a9aca72748f1b3d898ac29ae))
* **internal:** fix typing util function ([#266](https://github.com/Finch-API/finch-api-python/issues/266)) ([1c716b1](https://github.com/Finch-API/finch-api-python/commit/1c716b1c143ccaf8ae5a43a6cb98f1a1f313ae70))
* **internal:** share client instances between all tests ([#271](https://github.com/Finch-API/finch-api-python/issues/271)) ([23c95da](https://github.com/Finch-API/finch-api-python/commit/23c95da41afbb7315c7a8f00be52f5c53c369bd6))
* **internal:** speculative retry-after-ms support ([#267](https://github.com/Finch-API/finch-api-python/issues/267)) ([1549d50](https://github.com/Finch-API/finch-api-python/commit/1549d5007158207b9d3c399e5d0a739b10f80184))
* **internal:** support multipart data with overlapping keys ([#274](https://github.com/Finch-API/finch-api-python/issues/274)) ([cd412ed](https://github.com/Finch-API/finch-api-python/commit/cd412ed95b3925924f31ca86fdb882005685488c))
* **internal:** updates to proxy helper ([#264](https://github.com/Finch-API/finch-api-python/issues/264)) ([6d1df20](https://github.com/Finch-API/finch-api-python/commit/6d1df207d81021c3e11cbec9a8d8a158f178895c))
* lazy load raw resource class properties ([#268](https://github.com/Finch-API/finch-api-python/issues/268)) ([1f75530](https://github.com/Finch-API/finch-api-python/commit/1f755305f8842d6fa47464c4d18a935d5a47ea8b))

## 0.12.0 (2024-01-12)

Full Changelog: [v0.11.0...v0.12.0](https://github.com/Finch-API/finch-api-python/compare/v0.11.0...v0.12.0)

### Features

* **webhooks:** add types to the `unwrap` method ([#258](https://github.com/Finch-API/finch-api-python/issues/258)) ([9687a1e](https://github.com/Finch-API/finch-api-python/commit/9687a1e19097f89f1d671bac0d8c29496ab9c9f5))


### Documentation

* **readme:** improve api reference ([#260](https://github.com/Finch-API/finch-api-python/issues/260)) ([09ddece](https://github.com/Finch-API/finch-api-python/commit/09ddeceee4622e4f9ac9ac6f8eaa3ac3eb23a9e4))

## 0.11.0 (2024-01-11)

Full Changelog: [v0.10.0...v0.11.0](https://github.com/Finch-API/finch-api-python/compare/v0.10.0...v0.11.0)

### Features

* **client:** hook up sandbox auth ([#256](https://github.com/Finch-API/finch-api-python/issues/256)) ([13f29d3](https://github.com/Finch-API/finch-api-python/commit/13f29d37dd22e9f83010434e63e5efe428d3dda0))
* remove redundant endpoint, add sandbox client options (not yet used) ([#255](https://github.com/Finch-API/finch-api-python/issues/255)) ([3fbedde](https://github.com/Finch-API/finch-api-python/commit/3fbedde2c7eddc74193c6b60cc89021392b41c25))


### Chores

* **client:** improve debug logging for failed requests ([#257](https://github.com/Finch-API/finch-api-python/issues/257)) ([04a3069](https://github.com/Finch-API/finch-api-python/commit/04a306915f19ebdbad1ec25f90bc58bcfa9aff57))
* **internal:** rename unreleased connection status type ([#253](https://github.com/Finch-API/finch-api-python/issues/253)) ([e7f4e7d](https://github.com/Finch-API/finch-api-python/commit/e7f4e7da44347de96e49e0a802ea335cce56ec20))

## 0.10.0 (2024-01-09)

Full Changelog: [v0.9.5...v0.10.0](https://github.com/Finch-API/finch-api-python/compare/v0.9.5...v0.10.0)

### Features

* add `None` default value to nullable response properties ([#246](https://github.com/Finch-API/finch-api-python/issues/246)) ([a3c577c](https://github.com/Finch-API/finch-api-python/commit/a3c577c2408ca18de1cdfeaf513b2e92f06120c3))
* **api:** add method to create access token ([#249](https://github.com/Finch-API/finch-api-python/issues/249)) ([3dedeb6](https://github.com/Finch-API/finch-api-python/commit/3dedeb6bc0912e18d0574005eabe41490434bea1))
* **api:** add sandbox APIs ([#251](https://github.com/Finch-API/finch-api-python/issues/251)) ([3ac7bc5](https://github.com/Finch-API/finch-api-python/commit/3ac7bc52c912008baa9d2b6da548aea858b8fbde))


### Bug Fixes

* **client:** correctly use custom http client auth ([#242](https://github.com/Finch-API/finch-api-python/issues/242)) ([244aef9](https://github.com/Finch-API/finch-api-python/commit/244aef94986b9775df68c247dad9e1f576fd0415))


### Chores

* add .keep files for examples and custom code directories ([#250](https://github.com/Finch-API/finch-api-python/issues/250)) ([e5a7c17](https://github.com/Finch-API/finch-api-python/commit/e5a7c17686359f0a121c815635f70e83f0e21092))
* **internal:** bump license ([#244](https://github.com/Finch-API/finch-api-python/issues/244)) ([b7b0145](https://github.com/Finch-API/finch-api-python/commit/b7b01454503efda4542805d4fb335f39b301bc1f))
* **internal:** loosen type var restrictions ([#248](https://github.com/Finch-API/finch-api-python/issues/248)) ([f070165](https://github.com/Finch-API/finch-api-python/commit/f0701652f2e85b5d6b139eb68c2b3fe665618dd9))
* **internal:** replace isort with ruff ([#245](https://github.com/Finch-API/finch-api-python/issues/245)) ([82a7085](https://github.com/Finch-API/finch-api-python/commit/82a7085b46391bbb1a08f45d1fa4469c1225e3dd))
* **test:** update examples ([#252](https://github.com/Finch-API/finch-api-python/issues/252)) ([b802828](https://github.com/Finch-API/finch-api-python/commit/b802828c164bd32eab6e778128003a10d16d6dba))
* use property declarations for resource members ([#247](https://github.com/Finch-API/finch-api-python/issues/247)) ([acd29fd](https://github.com/Finch-API/finch-api-python/commit/acd29fd6138c0fa23ac429aa2b92e31791560bf4))

## 0.9.5 (2023-12-22)

Full Changelog: [v0.9.4...v0.9.5](https://github.com/Finch-API/finch-api-python/compare/v0.9.4...v0.9.5)

### Chores

* **internal:** add bin script ([#238](https://github.com/Finch-API/finch-api-python/issues/238)) ([9fe973e](https://github.com/Finch-API/finch-api-python/commit/9fe973ec0837b86eea3b42b9277403dae0abded5))
* **internal:** use ruff instead of black for formatting ([#241](https://github.com/Finch-API/finch-api-python/issues/241)) ([f27579e](https://github.com/Finch-API/finch-api-python/commit/f27579ec7e4e5088b9d2e7c6b87826dfebf6daf6))

## 0.9.4 (2023-12-20)

Full Changelog: [v0.9.3...v0.9.4](https://github.com/Finch-API/finch-api-python/compare/v0.9.3...v0.9.4)

### Chores

* **internal:** minor updates to pagination ([#236](https://github.com/Finch-API/finch-api-python/issues/236)) ([9fb357e](https://github.com/Finch-API/finch-api-python/commit/9fb357e18aa800fd21d62ecb31690abcb65502af))

## 0.9.3 (2023-12-19)

Full Changelog: [v0.9.2...v0.9.3](https://github.com/Finch-API/finch-api-python/compare/v0.9.2...v0.9.3)

### Chores

* **internal:** fix typos ([#233](https://github.com/Finch-API/finch-api-python/issues/233)) ([04e2063](https://github.com/Finch-API/finch-api-python/commit/04e2063da581e491e434c5a379b8ecee282c7691))
* **package:** bump minimum typing-extensions to 4.7 ([#235](https://github.com/Finch-API/finch-api-python/issues/235)) ([0851286](https://github.com/Finch-API/finch-api-python/commit/0851286146418a6235e2d3a26cd5d8f700a67234))

## 0.9.2 (2023-12-19)

Full Changelog: [v0.9.1...v0.9.2](https://github.com/Finch-API/finch-api-python/compare/v0.9.1...v0.9.2)

### Chores

* **internal:** minor utils restructuring ([#232](https://github.com/Finch-API/finch-api-python/issues/232)) ([222e949](https://github.com/Finch-API/finch-api-python/commit/222e94926d93f5afe9c1002556c37146cfde94a7))
* **internal:** updates to base client ([#231](https://github.com/Finch-API/finch-api-python/issues/231)) ([f435145](https://github.com/Finch-API/finch-api-python/commit/f4351455da869321b2172ac586f2a8c154bccdca))


### Documentation

* improve formatting ([#229](https://github.com/Finch-API/finch-api-python/issues/229)) ([1bf8f45](https://github.com/Finch-API/finch-api-python/commit/1bf8f45e7a6950d367e33531e5b649f152575575))

## 0.9.1 (2023-12-18)

Full Changelog: [v0.9.0...v0.9.1](https://github.com/Finch-API/finch-api-python/compare/v0.9.0...v0.9.1)

### Documentation

* replace &lt;br&gt; tags with newlines ([#227](https://github.com/Finch-API/finch-api-python/issues/227)) ([803ebd3](https://github.com/Finch-API/finch-api-python/commit/803ebd3ccf46ee0d6d2d75a804cfc67c1a298498))

## 0.9.0 (2023-12-17)

Full Changelog: [v0.8.2...v0.9.0](https://github.com/Finch-API/finch-api-python/compare/v0.8.2...v0.9.0)

### Features

* **api:** add `/jobs` endpoints ([#210](https://github.com/Finch-API/finch-api-python/issues/210)) ([cd3cc6f](https://github.com/Finch-API/finch-api-python/commit/cd3cc6febbb46537d6694303c52fbfa266e762cd))
* **api:** add `client_type` and `connection_type` to introspection ([#211](https://github.com/Finch-API/finch-api-python/issues/211)) ([d354f0a](https://github.com/Finch-API/finch-api-python/commit/d354f0a501deeea8090c0e2a6200302fe40a7638))
* **api:** add `lp` tax payer type enum value ([#218](https://github.com/Finch-API/finch-api-python/issues/218)) ([d0f1493](https://github.com/Finch-API/finch-api-python/commit/d0f1493c4bbbabe9fa9b7c5c3ef55588820ba87b))
* **pagination:** remove unused types ([#215](https://github.com/Finch-API/finch-api-python/issues/215)) ([9adf490](https://github.com/Finch-API/finch-api-python/commit/9adf490d6b23ddb642eb630be867690a8f8a8693))


### Bug Fixes

* avoid leaking memory when Client.with_options is used ([#220](https://github.com/Finch-API/finch-api-python/issues/220)) ([c634771](https://github.com/Finch-API/finch-api-python/commit/c6347717feebc43eb69d191aeee3369aa010e0a0))
* **client:** correct base_url setter implementation ([#207](https://github.com/Finch-API/finch-api-python/issues/207)) ([5e04fa7](https://github.com/Finch-API/finch-api-python/commit/5e04fa773d4603d0be73aa67268b17fdc4f6fed2))
* **client:** ensure retried requests are closed ([#204](https://github.com/Finch-API/finch-api-python/issues/204)) ([0659932](https://github.com/Finch-API/finch-api-python/commit/0659932aaaa69850982e6acbe076a4af7980efcd))
* **errors:** properly assign APIError.body ([#219](https://github.com/Finch-API/finch-api-python/issues/219)) ([ee8fb39](https://github.com/Finch-API/finch-api-python/commit/ee8fb3977610c5a7578353042553665a07943b42))


### Chores

* **ci:** run release workflow once per day ([#226](https://github.com/Finch-API/finch-api-python/issues/226)) ([7147466](https://github.com/Finch-API/finch-api-python/commit/7147466ca5ce520e88fb392bd2d84be99a03e2b7))
* **internal:** add tests for proxy change ([#203](https://github.com/Finch-API/finch-api-python/issues/203)) ([b5b9f79](https://github.com/Finch-API/finch-api-python/commit/b5b9f79c19e846e2e8fc3fd1faf905a65a6aa7c4))
* **internal:** enable more lint rules ([#217](https://github.com/Finch-API/finch-api-python/issues/217)) ([61018d4](https://github.com/Finch-API/finch-api-python/commit/61018d4794ec858953dc0a3746054dbc04807ff9))
* **internal:** reformat imports ([#213](https://github.com/Finch-API/finch-api-python/issues/213)) ([81a6e2f](https://github.com/Finch-API/finch-api-python/commit/81a6e2f22a5c5fe862c693a0b5b2affda78d88af))
* **internal:** reformat imports ([#216](https://github.com/Finch-API/finch-api-python/issues/216)) ([14c8df0](https://github.com/Finch-API/finch-api-python/commit/14c8df00568bba59acab45ff6cdef2cb04599b43))
* **internal:** replace string concatenation with f-strings ([#206](https://github.com/Finch-API/finch-api-python/issues/206)) ([7c920a3](https://github.com/Finch-API/finch-api-python/commit/7c920a33c103fadee08cd784f5d028f2ab19411f))
* **internal:** update formatting ([#214](https://github.com/Finch-API/finch-api-python/issues/214)) ([cd5253c](https://github.com/Finch-API/finch-api-python/commit/cd5253c9a8417eec88dc8c30fdfa817ec1519a9e))
* **internal:** update lock file ([#201](https://github.com/Finch-API/finch-api-python/issues/201)) ([42de23d](https://github.com/Finch-API/finch-api-python/commit/42de23d5c7a3b9253396b94af7884e7a9300b841))
* **internal:** updates to proxy helper ([#202](https://github.com/Finch-API/finch-api-python/issues/202)) ([2049c50](https://github.com/Finch-API/finch-api-python/commit/2049c50e723ec6ec4b4d46a18fa87800a58d581a))
* **package:** lift anyio v4 restriction ([#208](https://github.com/Finch-API/finch-api-python/issues/208)) ([e1ed4a5](https://github.com/Finch-API/finch-api-python/commit/e1ed4a53591362f5e2579e301b43529b64f2fc8b))


### Documentation

* improve README timeout comment ([#221](https://github.com/Finch-API/finch-api-python/issues/221)) ([1c946dd](https://github.com/Finch-API/finch-api-python/commit/1c946dd97fc43bfdda3346311282086af8cac6cb))
* **readme:** update example snippets ([#205](https://github.com/Finch-API/finch-api-python/issues/205)) ([4ff1a6b](https://github.com/Finch-API/finch-api-python/commit/4ff1a6b04ba8e3301ac6ff4a612bb8aab801abd0))


### Refactors

* **client:** simplify cleanup ([#222](https://github.com/Finch-API/finch-api-python/issues/222)) ([7f116d2](https://github.com/Finch-API/finch-api-python/commit/7f116d2665c22e08988fb01cbbb692c8c0b79fea))
* remove unused model types used in params ([#224](https://github.com/Finch-API/finch-api-python/issues/224)) ([f0b3fb7](https://github.com/Finch-API/finch-api-python/commit/f0b3fb7fceb4cdfe42abc5e49e04de30633cc55c))
* simplify internal error handling ([#223](https://github.com/Finch-API/finch-api-python/issues/223)) ([481dc7d](https://github.com/Finch-API/finch-api-python/commit/481dc7de11733b2493e820ff241b7999d873fd16))

## 0.8.2 (2023-11-28)

Full Changelog: [v0.8.1...v0.8.2](https://github.com/Finch-API/finch-api-python/compare/v0.8.1...v0.8.2)

### Chores

* **deps:** bump mypy to v1.7.1 ([#199](https://github.com/Finch-API/finch-api-python/issues/199)) ([30fe5d2](https://github.com/Finch-API/finch-api-python/commit/30fe5d210c738a7df4f967de558de29cde1f3d38))

## 0.8.1 (2023-11-24)

Full Changelog: [v0.8.0...v0.8.1](https://github.com/Finch-API/finch-api-python/compare/v0.8.0...v0.8.1)

### Chores

* **internal:** options updates ([#195](https://github.com/Finch-API/finch-api-python/issues/195)) ([0dd9a28](https://github.com/Finch-API/finch-api-python/commit/0dd9a2830e69c0fe555ca8dc4fd164ecdaeda490))
* **internal:** revert recent options change ([#197](https://github.com/Finch-API/finch-api-python/issues/197)) ([e10ebe4](https://github.com/Finch-API/finch-api-python/commit/e10ebe4151a6c55884967acfc83aa92163162db2))
* **internal:** send more detailed x-stainless headers ([#198](https://github.com/Finch-API/finch-api-python/issues/198)) ([ca854cd](https://github.com/Finch-API/finch-api-python/commit/ca854cdb23af269eb9d89bc3407e5c6c18e0c0df))

## 0.8.0 (2023-11-21)

Full Changelog: [v0.7.1...v0.8.0](https://github.com/Finch-API/finch-api-python/compare/v0.7.1...v0.8.0)

### Features

* **api:** updates ([#192](https://github.com/Finch-API/finch-api-python/issues/192)) ([8f03e74](https://github.com/Finch-API/finch-api-python/commit/8f03e74f6dbc3e9c2e9543e74b06dba90fe8bbbb))


### Bug Fixes

* **client:** attempt to parse unknown json content types ([#191](https://github.com/Finch-API/finch-api-python/issues/191)) ([aad45fe](https://github.com/Finch-API/finch-api-python/commit/aad45fee8d71d2b6499e71f7e37be08f8cb5a71a))


### Chores

* **client:** improve copy method ([#193](https://github.com/Finch-API/finch-api-python/issues/193)) ([00fe295](https://github.com/Finch-API/finch-api-python/commit/00fe2958163a4236cd678e6825d636608ad3a9e6))
* **internal:** update type hint for helper function ([#189](https://github.com/Finch-API/finch-api-python/issues/189)) ([0fb6bff](https://github.com/Finch-API/finch-api-python/commit/0fb6bff18863f51e8abe8c89e70eee72c49f44bf))
* **package:** add license classifier metadata ([#194](https://github.com/Finch-API/finch-api-python/issues/194)) ([0ab421b](https://github.com/Finch-API/finch-api-python/commit/0ab421b10ab73d796e2a20a649235669047abb33))

## 0.7.1 (2023-11-16)

Full Changelog: [v0.7.0...v0.7.1](https://github.com/Finch-API/finch-api-python/compare/v0.7.0...v0.7.1)

### Documentation

* **readme:** minor updates ([#187](https://github.com/Finch-API/finch-api-python/issues/187)) ([244fc4c](https://github.com/Finch-API/finch-api-python/commit/244fc4cd912103511589f53d9c2695396a172e1e))

## 0.7.0 (2023-11-15)

Full Changelog: [v0.6.0...v0.7.0](https://github.com/Finch-API/finch-api-python/compare/v0.6.0...v0.7.0)

### Features

* **api:** updates ([#184](https://github.com/Finch-API/finch-api-python/issues/184)) ([1fbf21e](https://github.com/Finch-API/finch-api-python/commit/1fbf21e96dc700db462b619da54897ce156301a9))
* **client:** support passing chunk size for binary responses ([#175](https://github.com/Finch-API/finch-api-python/issues/175)) ([3d02d4b](https://github.com/Finch-API/finch-api-python/commit/3d02d4ba528ad199981a185def69bb80d939d445))
* **client:** support reading the base url from an env variable ([#186](https://github.com/Finch-API/finch-api-python/issues/186)) ([bb2dc38](https://github.com/Finch-API/finch-api-python/commit/bb2dc38e25da74fcbcdc2a34b4706ec304e9657f))


### Bug Fixes

* **client:** retry if SSLWantReadError occurs in the async client ([#181](https://github.com/Finch-API/finch-api-python/issues/181)) ([b2a7d2c](https://github.com/Finch-API/finch-api-python/commit/b2a7d2c0a617f358a12e7556fc53b740880892a4))
* **client:** serialise pydantic v1 default fields correctly in params ([#180](https://github.com/Finch-API/finch-api-python/issues/180)) ([cb69944](https://github.com/Finch-API/finch-api-python/commit/cb6994491d3c2bf4112443018bc7d2d6d2b78fd4))
* **models:** mark unknown fields as set in pydantic v1 ([#179](https://github.com/Finch-API/finch-api-python/issues/179)) ([c8261c9](https://github.com/Finch-API/finch-api-python/commit/c8261c9fb39b0a275dde59a78c67feb15d84c0f9))


### Chores

* **internal:** base client updates ([#178](https://github.com/Finch-API/finch-api-python/issues/178)) ([d06251d](https://github.com/Finch-API/finch-api-python/commit/d06251dfdb660fc7843b55c533f5b59906197160))
* **internal:** fix devcontainer interpeter path ([#183](https://github.com/Finch-API/finch-api-python/issues/183)) ([ca48726](https://github.com/Finch-API/finch-api-python/commit/ca487263a47beab1f4dce8c052e734358d6893ef))
* **internal:** fix typo in NotGiven docstring ([#182](https://github.com/Finch-API/finch-api-python/issues/182)) ([ca198e9](https://github.com/Finch-API/finch-api-python/commit/ca198e9a817cf76eadd912909a4581ef1ad2fd29))


### Documentation

* fix code comment typo ([#185](https://github.com/Finch-API/finch-api-python/issues/185)) ([09df068](https://github.com/Finch-API/finch-api-python/commit/09df068fad1545affb78bb5a982eb4ba4c9ed080))
* reword package description ([#177](https://github.com/Finch-API/finch-api-python/issues/177)) ([ee5340a](https://github.com/Finch-API/finch-api-python/commit/ee5340ae2a36d26e2c9e12add86e8ba0a1603d2e))

## 0.6.0 (2023-11-08)

Full Changelog: [v0.5.0...v0.6.0](https://github.com/Finch-API/finch-api-python/compare/v0.5.0...v0.6.0)

### Features

* **client:** allow binary returns ([#164](https://github.com/Finch-API/finch-api-python/issues/164)) ([6322114](https://github.com/Finch-API/finch-api-python/commit/6322114c6e752686d4d3f502df94339037a44698))
* **client:** support passing BaseModels to request params at runtime ([#166](https://github.com/Finch-API/finch-api-python/issues/166)) ([f3e7e76](https://github.com/Finch-API/finch-api-python/commit/f3e7e763c9e1809b6d84e78720465a96daa11ec2))
* **client:** support passing httpx.Timeout to method timeout argument ([#171](https://github.com/Finch-API/finch-api-python/issues/171)) ([a3dcd4b](https://github.com/Finch-API/finch-api-python/commit/a3dcd4b1add4499894bfc4f63dfe3f46b9a3a2e9))


### Bug Fixes

* **binaries:** don't synchronously block in astream_to_file ([#167](https://github.com/Finch-API/finch-api-python/issues/167)) ([c607d54](https://github.com/Finch-API/finch-api-python/commit/c607d545379a03d0926aef998e246fd33009d716))
* prevent TypeError in Python 3.8 (ABC is not subscriptable) ([#170](https://github.com/Finch-API/finch-api-python/issues/170)) ([fc12d83](https://github.com/Finch-API/finch-api-python/commit/fc12d835d80d6d7f076aa81ecfb5fcc318c80261))


### Chores

* **docs:** fix github links ([#173](https://github.com/Finch-API/finch-api-python/issues/173)) ([9a8407d](https://github.com/Finch-API/finch-api-python/commit/9a8407df5c7e44c3466c2fb860fcbd0d162a9d40))
* **docs:** fix some typos ([#172](https://github.com/Finch-API/finch-api-python/issues/172)) ([19702d1](https://github.com/Finch-API/finch-api-python/commit/19702d1b40f8e3fbfdf35d1da0645a14c422cdb7))
* **internal:** improve github devcontainer setup ([#174](https://github.com/Finch-API/finch-api-python/issues/174)) ([5334b9c](https://github.com/Finch-API/finch-api-python/commit/5334b9cb09e65c07495a4b8ae3910547e0121539))
* **internal:** remove unused int/float conversion ([#168](https://github.com/Finch-API/finch-api-python/issues/168)) ([69faf73](https://github.com/Finch-API/finch-api-python/commit/69faf737601c196eb3fa53fa2575c9c3a53a0d28))


### Documentation

* **readme:** improve example snippets ([#169](https://github.com/Finch-API/finch-api-python/issues/169)) ([37fe000](https://github.com/Finch-API/finch-api-python/commit/37fe0007d4c1643a14aae4e580ebebf537963399))

## 0.5.0 (2023-10-31)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/Finch-API/finch-api-python/compare/v0.4.0...v0.5.0)

### Features

* **github:** include a devcontainer setup ([#162](https://github.com/Finch-API/finch-api-python/issues/162)) ([e309b43](https://github.com/Finch-API/finch-api-python/commit/e309b43e522701f24a7e66e17f3701fe20a5410f))

## 0.4.0 (2023-10-27)

Full Changelog: [v0.3.2...v0.4.0](https://github.com/Finch-API/finch-api-python/compare/v0.3.2...v0.4.0)

### Features

* **package:** add classifiers ([#160](https://github.com/Finch-API/finch-api-python/issues/160)) ([36a57af](https://github.com/Finch-API/finch-api-python/commit/36a57af03d936fb73572380fb3ac88c468899e92))

## 0.3.2 (2023-10-27)

Full Changelog: [v0.3.1...v0.3.2](https://github.com/Finch-API/finch-api-python/compare/v0.3.1...v0.3.2)

### Chores

* **internal:** minor restructuring of base client ([#158](https://github.com/Finch-API/finch-api-python/issues/158)) ([4aee7a7](https://github.com/Finch-API/finch-api-python/commit/4aee7a757122de18ee54ccecc5a5698e19511aaf))

## 0.3.1 (2023-10-27)

Full Changelog: [v0.3.0...v0.3.1](https://github.com/Finch-API/finch-api-python/compare/v0.3.0...v0.3.1)

## 0.3.0 (2023-10-27)

Full Changelog: [v0.2.3...v0.3.0](https://github.com/finch-api/finch-api-python/compare/v0.2.3...v0.3.0)

### Features

* **client:** adjust retry behavior to be exponential backoff ([#149](https://github.com/finch-api/finch-api-python/issues/149)) ([6c76643](https://github.com/finch-api/finch-api-python/commit/6c766434ba25b5684c41261dfd68355ea9c347ad))
* **client:** improve file upload types ([#148](https://github.com/finch-api/finch-api-python/issues/148)) ([7f9db48](https://github.com/finch-api/finch-api-python/commit/7f9db48ced6c9914cc65ad6e071f3e10ec02885c))
* **client:** support accessing raw response objects ([#154](https://github.com/finch-api/finch-api-python/issues/154)) ([10638eb](https://github.com/finch-api/finch-api-python/commit/10638eb2689ce1a4a522c989df8a9a474e0590f8))


### Chores

* **internal:** require explicit overrides ([#153](https://github.com/finch-api/finch-api-python/issues/153)) ([9ffdf66](https://github.com/finch-api/finch-api-python/commit/9ffdf669051d12e34078205d49d12b7c55909611))


### Documentation

* improve to dictionary example ([#151](https://github.com/finch-api/finch-api-python/issues/151)) ([098d453](https://github.com/finch-api/finch-api-python/commit/098d453e1f1170d14362090500c460fba36d70e9))

## 0.2.3 (2023-10-20)

Full Changelog: [v0.2.2...v0.2.3](https://github.com/Finch-API/finch-api-python/compare/v0.2.2...v0.2.3)

### Chores

* **internal:** bump mypy ([#147](https://github.com/Finch-API/finch-api-python/issues/147)) ([da22ad6](https://github.com/Finch-API/finch-api-python/commit/da22ad671a2d6c3779283aade3e27af8bfd2024e))
* **internal:** bump pyright ([#145](https://github.com/Finch-API/finch-api-python/issues/145)) ([8d62f69](https://github.com/Finch-API/finch-api-python/commit/8d62f69efd62ca6df00cda8af30655fde1e2f0f0))

## 0.2.2 (2023-10-19)

Full Changelog: [v0.2.1...v0.2.2](https://github.com/Finch-API/finch-api-python/compare/v0.2.1...v0.2.2)

## 0.2.1 (2023-10-19)

Full Changelog: [v0.2.0...v0.2.1](https://github.com/Finch-API/finch-api-python/compare/v0.2.0...v0.2.1)

### Chores

* **internal:** update gitignore ([#141](https://github.com/Finch-API/finch-api-python/issues/141)) ([f4325e8](https://github.com/Finch-API/finch-api-python/commit/f4325e83bc9c96578b55c65ede49b95b6c0bfc5e))
* **internal:** update gitignore ([#142](https://github.com/Finch-API/finch-api-python/issues/142)) ([c5cb20a](https://github.com/Finch-API/finch-api-python/commit/c5cb20a35900618e865ab599a8401d87a174045e))
* **internal:** update lock file ([#139](https://github.com/Finch-API/finch-api-python/issues/139)) ([17c0b12](https://github.com/Finch-API/finch-api-python/commit/17c0b125bb03a6d9ef6657a01b67ce680b76ce5d))

## 0.2.0 (2023-10-17)

Full Changelog: [v0.1.5...v0.2.0](https://github.com/Finch-API/finch-api-python/compare/v0.1.5...v0.2.0)

### Features

* **client:** add logging setup ([#127](https://github.com/Finch-API/finch-api-python/issues/127)) ([71aab4b](https://github.com/Finch-API/finch-api-python/commit/71aab4bab20f465005c6300bdedf46862d7fdb82))
* **client:** add support for passing in a httpx client ([#123](https://github.com/Finch-API/finch-api-python/issues/123)) ([623f5bc](https://github.com/Finch-API/finch-api-python/commit/623f5bc8c460e8e880ebc932c8a0f4a4ba780396))
* **client:** support passing httpx.URL instances to base_url ([#138](https://github.com/Finch-API/finch-api-python/issues/138)) ([0aad4df](https://github.com/Finch-API/finch-api-python/commit/0aad4df2c3a86f60ff9a28fc7b28ea2012541257))
* make webhook headers case insensitive ([#130](https://github.com/Finch-API/finch-api-python/issues/130)) ([3af34f9](https://github.com/Finch-API/finch-api-python/commit/3af34f9a71dde0fa60ac7c2aa75e1273e8431015))


### Bug Fixes

* **client:** accept io.IOBase instances in file params ([#134](https://github.com/Finch-API/finch-api-python/issues/134)) ([1297832](https://github.com/Finch-API/finch-api-python/commit/1297832b447ed973ab39b93a329550151747a899))
* **client:** correctly handle arguments with env vars ([#128](https://github.com/Finch-API/finch-api-python/issues/128)) ([e502b18](https://github.com/Finch-API/finch-api-python/commit/e502b18337da39095aee811ea3d69576085602a4))
* correct benfits to benefits ([#125](https://github.com/Finch-API/finch-api-python/issues/125)) ([9e2c02a](https://github.com/Finch-API/finch-api-python/commit/9e2c02ad1f53d94ed523e340751b39f10ebbe483))


### Chores

* **internal:** cleanup some redundant code ([#133](https://github.com/Finch-API/finch-api-python/issues/133)) ([88e49bc](https://github.com/Finch-API/finch-api-python/commit/88e49bcc474195cde09d127d028e3a427b13e9a2))
* **internal:** enable lint rule ([#132](https://github.com/Finch-API/finch-api-python/issues/132)) ([8e266e8](https://github.com/Finch-API/finch-api-python/commit/8e266e82511822cfefc7d877300382a05ca2f25e))
* **internal:** improve publish script ([#137](https://github.com/Finch-API/finch-api-python/issues/137)) ([78cd8ba](https://github.com/Finch-API/finch-api-python/commit/78cd8bad7146ab40a16342d9d0c838d36c041c23))
* **internal:** migrate from Poetry to Rye ([#136](https://github.com/Finch-API/finch-api-python/issues/136)) ([ac49d7c](https://github.com/Finch-API/finch-api-python/commit/ac49d7cd8721c46ad2a1ed77c5f5b75eca7ad4f9))
* update comment ([#131](https://github.com/Finch-API/finch-api-python/issues/131)) ([20aa00a](https://github.com/Finch-API/finch-api-python/commit/20aa00ac06e4104b74c047cc75720b2aa77c2f4a))


### Documentation

* organisation -&gt; organization (UK to US English) ([#135](https://github.com/Finch-API/finch-api-python/issues/135)) ([2e278bd](https://github.com/Finch-API/finch-api-python/commit/2e278bd482dc7407689142037df9fd3bfa15f05e))


### Refactors

* **test:** refactor authentication tests ([#126](https://github.com/Finch-API/finch-api-python/issues/126)) ([88b79b5](https://github.com/Finch-API/finch-api-python/commit/88b79b5a98bda98ae1b6562b385db6ca53105707))

## 0.1.5 (2023-10-09)

Full Changelog: [v0.1.4...v0.1.5](https://github.com/Finch-API/finch-api-python/compare/v0.1.4...v0.1.5)

### Features

* **client:** add forwards-compatible pydantic methods ([#121](https://github.com/Finch-API/finch-api-python/issues/121)) ([b03289d](https://github.com/Finch-API/finch-api-python/commit/b03289d43c95ae13ea16ad3b23cd967d1a28ec34))

## 0.1.4 (2023-10-04)

Full Changelog: [v0.1.3...v0.1.4](https://github.com/Finch-API/finch-api-python/compare/v0.1.3...v0.1.4)

### Features

* **api:** add `/forward` endpoint and other updates ([#116](https://github.com/Finch-API/finch-api-python/issues/116)) ([ef97220](https://github.com/Finch-API/finch-api-python/commit/ef9722064915cbf6f646df514c1a35914a8b2b3f))
* **client:** handle retry-after header with a date format ([#113](https://github.com/Finch-API/finch-api-python/issues/113)) ([b90cd33](https://github.com/Finch-API/finch-api-python/commit/b90cd335063941a7a58a8d93f065f6bcaf310238))


### Chores

* **docs:** adjust some docstrings ([#117](https://github.com/Finch-API/finch-api-python/issues/117)) ([7b68074](https://github.com/Finch-API/finch-api-python/commit/7b6807452c519b2734b2056e48e8592291821752))
* **docs:** adjust some docstrings ([#119](https://github.com/Finch-API/finch-api-python/issues/119)) ([0b9561d](https://github.com/Finch-API/finch-api-python/commit/0b9561d1377930da45d3b816308b630827109dd3))
* **tests:** improve raw response test ([#110](https://github.com/Finch-API/finch-api-python/issues/110)) ([a54268b](https://github.com/Finch-API/finch-api-python/commit/a54268bec11f79d4421af583fb2743ff078eed92))
* **tests:** update test examples ([#118](https://github.com/Finch-API/finch-api-python/issues/118)) ([03a9546](https://github.com/Finch-API/finch-api-python/commit/03a954632c55be84ea4b37f1d69b16aa7199909e))

## 0.1.3 (2023-09-25)

Full Changelog: [v0.1.2...v0.1.3](https://github.com/Finch-API/finch-api-python/compare/v0.1.2...v0.1.3)

### Features

* **ci:** add reviewers ([#106](https://github.com/Finch-API/finch-api-python/issues/106)) ([6cced26](https://github.com/Finch-API/finch-api-python/commit/6cced26464cfd952be880617e0b1fd8321d4ecff))
* **package:** export a root error type ([#108](https://github.com/Finch-API/finch-api-python/issues/108)) ([9ddf707](https://github.com/Finch-API/finch-api-python/commit/9ddf707ef7480471ee19e8fa426c47a3232ad736))


### Bug Fixes

* **client:** don't error by default for unexpected content types ([#104](https://github.com/Finch-API/finch-api-python/issues/104)) ([61dd6ba](https://github.com/Finch-API/finch-api-python/commit/61dd6ba7db2c872d6b234dad3a5abd8a3299cb86))


### Chores

* **internal:** move error classes from _base_exceptions to _exceptions (⚠️ breaking) ([#107](https://github.com/Finch-API/finch-api-python/issues/107)) ([6f6c4a1](https://github.com/Finch-API/finch-api-python/commit/6f6c4a14052fcfba58c8ef9c990f5a7817a59a24))

## 0.1.2 (2023-09-19)

Full Changelog: [v0.1.1...v0.1.2](https://github.com/Finch-API/finch-api-python/compare/v0.1.1...v0.1.2)

### Features

* **client:** retry on 408 Request Timeout ([#99](https://github.com/Finch-API/finch-api-python/issues/99)) ([f8d0bbf](https://github.com/Finch-API/finch-api-python/commit/f8d0bbf9f9f3bd310d4d0cad6f4f43f0a2393273))


### Bug Fixes

* **client:** properly configure model set fields ([#98](https://github.com/Finch-API/finch-api-python/issues/98)) ([ada3ad6](https://github.com/Finch-API/finch-api-python/commit/ada3ad60c40e1b26fcb0a12be0686df82f523554))


### Chores

* **api:** remove deprecated & unused ATS API ([#103](https://github.com/Finch-API/finch-api-python/issues/103)) ([96b9a92](https://github.com/Finch-API/finch-api-python/commit/96b9a923ef83207e9b3c20676cde3690a4c368d6))
* **internal:** add helpers ([#100](https://github.com/Finch-API/finch-api-python/issues/100)) ([fec8c01](https://github.com/Finch-API/finch-api-python/commit/fec8c01ac4bee0f2a39ed42e0b4d6b2bf170ebf1))


### Documentation

* add some missing inline documentation ([#95](https://github.com/Finch-API/finch-api-python/issues/95)) ([dc178c6](https://github.com/Finch-API/finch-api-python/commit/dc178c60adc0e38291c94d2d9e5347b528e4edbe))

## 0.1.1 (2023-09-11)

Full Changelog: [v0.1.0...v0.1.1](https://github.com/Finch-API/finch-api-python/compare/v0.1.0...v0.1.1)

### Features

* add webhook verification methods ([#89](https://github.com/Finch-API/finch-api-python/issues/89)) ([483ffef](https://github.com/Finch-API/finch-api-python/commit/483ffefdaf118a1f9d496dfb5309ced17fe1ffb5))


### Bug Fixes

* **client:** properly handle optional file params ([#88](https://github.com/Finch-API/finch-api-python/issues/88)) ([77b9914](https://github.com/Finch-API/finch-api-python/commit/77b991409d71ca0e608082f54c00824f00d0841d))
* **pagination:** don't duplicate shared types ([#86](https://github.com/Finch-API/finch-api-python/issues/86)) ([3f5d18f](https://github.com/Finch-API/finch-api-python/commit/3f5d18f2a71488e6d5248acaed8e9b68c1d6a15d))


### Chores

* **internal:** add example for configuration ([#81](https://github.com/Finch-API/finch-api-python/issues/81)) ([a71605a](https://github.com/Finch-API/finch-api-python/commit/a71605a090760aa91120c16265f81bd742376d04))
* **internal:** minor formatting changes ([#87](https://github.com/Finch-API/finch-api-python/issues/87)) ([f940fb2](https://github.com/Finch-API/finch-api-python/commit/f940fb2320ce901025eb34f6fbab42a70f80dd37))
* **internal:** minor restructuring ([#84](https://github.com/Finch-API/finch-api-python/issues/84)) ([fafab61](https://github.com/Finch-API/finch-api-python/commit/fafab61d4b247255be99c3c57d7e8975c8ee73ad))
* **internal:** minor update ([#91](https://github.com/Finch-API/finch-api-python/issues/91)) ([1bd2f68](https://github.com/Finch-API/finch-api-python/commit/1bd2f68229cb690b04b2610f0e3bc7cc7c8932d4))
* **internal:** update base client ([#90](https://github.com/Finch-API/finch-api-python/issues/90)) ([ee7284a](https://github.com/Finch-API/finch-api-python/commit/ee7284a84d96158765307011cf8a674b17579894))
* **internal:** update pyright ([#94](https://github.com/Finch-API/finch-api-python/issues/94)) ([9209bca](https://github.com/Finch-API/finch-api-python/commit/9209bca492b41adbd91b00f13d48570e44954e1e))
* **internal:** updates ([#93](https://github.com/Finch-API/finch-api-python/issues/93)) ([01662d9](https://github.com/Finch-API/finch-api-python/commit/01662d9c27a615ae0a638a55df606a77bc98ccbb))


### Documentation

* **readme:** add link to api.md ([#92](https://github.com/Finch-API/finch-api-python/issues/92)) ([4770119](https://github.com/Finch-API/finch-api-python/commit/477011938cf7128f06364fa69db8dd9fa244f5b8))
* **readme:** reference pydantic helpers ([#85](https://github.com/Finch-API/finch-api-python/issues/85)) ([95d0870](https://github.com/Finch-API/finch-api-python/commit/95d087023e69a17aabcc18521078ee2fad106bf7))

## 0.1.0 (2023-08-29)

Full Changelog: [v0.0.11...v0.1.0](https://github.com/Finch-API/finch-api-python/compare/v0.0.11...v0.1.0)

### ⚠ BREAKING CHANGES

* **client:** restructure some methods ([#80](https://github.com/Finch-API/finch-api-python/issues/80))

### Features

* **client:** restructure some methods ([#80](https://github.com/Finch-API/finch-api-python/issues/80)) ([21abe3d](https://github.com/Finch-API/finch-api-python/commit/21abe3d79c572eb6cb232edac37b2d89bf3061e8))


### Chores

* **ci:** setup workflows to create releases and release PRs ([#77](https://github.com/Finch-API/finch-api-python/issues/77)) ([2af3cc1](https://github.com/Finch-API/finch-api-python/commit/2af3cc1013ba8ceb409699a17058a758ae9916ca))

## [0.0.11](https://github.com/Finch-API/finch-api-python/compare/v0.0.10...v0.0.11) (2023-08-26)


### Chores

* **internal:** remove reviewer ([#74](https://github.com/Finch-API/finch-api-python/issues/74)) ([2dfb7fa](https://github.com/Finch-API/finch-api-python/commit/2dfb7fae29910aa164a9ff3dbd708189afb9b2ff))

## [0.0.10](https://github.com/Finch-API/finch-api-python/compare/v0.0.9...v0.0.10) (2023-08-24)


### Chores

* **internal:** bump pydantic dep ([#69](https://github.com/Finch-API/finch-api-python/issues/69)) ([a8f406f](https://github.com/Finch-API/finch-api-python/commit/a8f406fe52ad5e5594f7b595a9c033db0d771e7c))
* **internal:** update anyio ([#71](https://github.com/Finch-API/finch-api-python/issues/71)) ([a5a05af](https://github.com/Finch-API/finch-api-python/commit/a5a05af8964b90a4494cc01faca58f6259dacd58))

## [0.0.9](https://github.com/Finch-API/finch-api-python/compare/v0.0.8...v0.0.9) (2023-08-17)


### Features

* add support for Pydantic v2 ([#66](https://github.com/Finch-API/finch-api-python/issues/66)) ([85d7032](https://github.com/Finch-API/finch-api-python/commit/85d7032f70ae6bd294d96916a91eb42c57a4f6ed))

## [0.0.8](https://github.com/Finch-API/finch-api-python/compare/v0.0.7...v0.0.8) (2023-08-16)


### Features

* allow a default timeout to be set for clients ([#61](https://github.com/Finch-API/finch-api-python/issues/61)) ([0ac3cc6](https://github.com/Finch-API/finch-api-python/commit/0ac3cc62589f8ee0a1152fcaa242106cdfbdeae4))


### Documentation

* **readme:** remove beta status + document versioning policy ([#54](https://github.com/Finch-API/finch-api-python/issues/54)) ([a749f3e](https://github.com/Finch-API/finch-api-python/commit/a749f3edae42ea0b025be4966cd0907600c238e5))


### Styles

* prefer importing types directly instead of module names ([#62](https://github.com/Finch-API/finch-api-python/issues/62)) ([f7dfd51](https://github.com/Finch-API/finch-api-python/commit/f7dfd513c4e88dbed9b10ed6f37830fcf0c07762))


### Chores

* assign default reviewers to release PRs ([#63](https://github.com/Finch-API/finch-api-python/issues/63)) ([502f5c5](https://github.com/Finch-API/finch-api-python/commit/502f5c53bcfff104ea961977b273ffa07594913c))
* **deps:** bump typing-extensions to 4.5 ([#59](https://github.com/Finch-API/finch-api-python/issues/59)) ([d489180](https://github.com/Finch-API/finch-api-python/commit/d489180f9d9ccc748c945be549585937c8a9fc5b))
* **internal/deps:** update lock file ([#58](https://github.com/Finch-API/finch-api-python/issues/58)) ([a5511cf](https://github.com/Finch-API/finch-api-python/commit/a5511cf43a9629d1cd7fd33fbd76be71c22c6215))
* **internal:** bump certifi dependency ([#56](https://github.com/Finch-API/finch-api-python/issues/56)) ([b9506e9](https://github.com/Finch-API/finch-api-python/commit/b9506e96129b867d2fa26836feccb9549602c6ef))
* **internal:** bump lock file ([#53](https://github.com/Finch-API/finch-api-python/issues/53)) ([39d2f3f](https://github.com/Finch-API/finch-api-python/commit/39d2f3fcb929c93e6fdc434c7e64914f606447ae))
* **internal:** bump pytest-asyncio ([#60](https://github.com/Finch-API/finch-api-python/issues/60)) ([4160d43](https://github.com/Finch-API/finch-api-python/commit/4160d43c3df4da4d435862364e3a0cc7b57b5776))
* **internal:** minor formatting change ([#64](https://github.com/Finch-API/finch-api-python/issues/64)) ([aff405c](https://github.com/Finch-API/finch-api-python/commit/aff405cf043ac05b3b1fb1351b7700f29eb24e3c))
* **internal:** minor import restructuring ([#57](https://github.com/Finch-API/finch-api-python/issues/57)) ([bead8c1](https://github.com/Finch-API/finch-api-python/commit/bead8c1eb95b468985545e636df6d81ac14aa16c))
* **internal:** update mypy to v1.4.1 ([#51](https://github.com/Finch-API/finch-api-python/issues/51)) ([9427d13](https://github.com/Finch-API/finch-api-python/commit/9427d13d5f2baec5fd5de52711210c33daf9f271))
* **internal:** update ruff to v0.0.282 ([#55](https://github.com/Finch-API/finch-api-python/issues/55)) ([0f311c4](https://github.com/Finch-API/finch-api-python/commit/0f311c4e0ac5c0a81e2b9a2ff7364b1831ca02e4))

## [0.0.7](https://github.com/Finch-API/finch-api-python/compare/v0.0.6...v0.0.7) (2023-08-01)


### Documentation

* **readme:** use `client` everywhere for consistency ([5a2c941](https://github.com/Finch-API/finch-api-python/commit/5a2c941e02c068fa9d3da1665099f1657812c1ea))


### Chores

* **internal:** bump pyright ([#48](https://github.com/Finch-API/finch-api-python/issues/48)) ([36353e3](https://github.com/Finch-API/finch-api-python/commit/36353e36693a2ee73cc2d745f893c90190235f92))
* **internal:** bump pyright ([#49](https://github.com/Finch-API/finch-api-python/issues/49)) ([bd4d420](https://github.com/Finch-API/finch-api-python/commit/bd4d4207aab19ad76e8d9a520c2c2c2c563b788c))
* **internal:** minor refactoring of client instantiation ([1eff35f](https://github.com/Finch-API/finch-api-python/commit/1eff35f077f28c82fbcc594053d6ecf9088e20e1))
* **internal:** minor reformatting of code ([#46](https://github.com/Finch-API/finch-api-python/issues/46)) ([8ed806e](https://github.com/Finch-API/finch-api-python/commit/8ed806e6c94f0bb315b395d5257ea883401151bc))
* remove unused resource classes ([def0f2e](https://github.com/Finch-API/finch-api-python/commit/def0f2e0a09b99c50ed3aaecb5e5ba0bf22ca618))

## [0.0.6](https://github.com/Finch-API/finch-api-python/compare/v0.0.5...v0.0.6) (2023-07-22)


### Documentation

* **readme:** reference "client" in errors section and add missing import ([#43](https://github.com/Finch-API/finch-api-python/issues/43)) ([3d5a742](https://github.com/Finch-API/finch-api-python/commit/3d5a742ce6b1341377368fd36b092bef024796f3))

## [0.0.5](https://github.com/Finch-API/finch-api-python/compare/v0.0.4...v0.0.5) (2023-07-17)


### Chores

* **internal:** add `codegen.log` to `.gitignore` ([#40](https://github.com/Finch-API/finch-api-python/issues/40)) ([54f5028](https://github.com/Finch-API/finch-api-python/commit/54f50284611843b4a40986d6f553af4e6e5a5198))

## [0.0.4](https://github.com/Finch-API/finch-api-python/compare/v0.0.3...v0.0.4) (2023-07-12)


### Chores

* **package:** pin major versions of dependencies ([#36](https://github.com/Finch-API/finch-api-python/issues/36)) ([e8b1500](https://github.com/Finch-API/finch-api-python/commit/e8b1500ca2c3b309fcc27197b4d5cd76cb42632a))
* **package:** pin major versions of dependencies ([#38](https://github.com/Finch-API/finch-api-python/issues/38)) ([ac82ea9](https://github.com/Finch-API/finch-api-python/commit/ac82ea965df7124d29293fda0af92467a876c03d))

## [0.0.3](https://github.com/Finch-API/finch-api-python/compare/v0.0.2...v0.0.3) (2023-07-07)


### Bug Fixes

* **deps:** pin pydantic to less than v2.0 ([#32](https://github.com/Finch-API/finch-api-python/issues/32)) ([8b7f0df](https://github.com/Finch-API/finch-api-python/commit/8b7f0dffff0a273ae5a5c8e3ce4d48a238e7f8bf))
* **sse:** small improvement to handling server-sent events ([#11](https://github.com/Finch-API/finch-api-python/issues/11)) ([05796db](https://github.com/Finch-API/finch-api-python/commit/05796dbac873826cb5aff667308e45395fe80e34))
* **types:** correct items type for `individuals` arg in `enroll_many` ([#15](https://github.com/Finch-API/finch-api-python/issues/15)) ([3c7b4dd](https://github.com/Finch-API/finch-api-python/commit/3c7b4ddd73ca474303824f6b672614a9e6f7b3a0))


### Styles

* minor reordering of types and properties ([#29](https://github.com/Finch-API/finch-api-python/issues/29)) ([ee4e136](https://github.com/Finch-API/finch-api-python/commit/ee4e1364fc7a7aca22851382e38a3715aabc42e3))


### Documentation

* add trailing newlines ([#28](https://github.com/Finch-API/finch-api-python/issues/28)) ([0f3fb71](https://github.com/Finch-API/finch-api-python/commit/0f3fb71bd87906e38b1323f3ef20155f4216ba99))
* **api.md:** minor restructuring ([#31](https://github.com/Finch-API/finch-api-python/issues/31)) ([69bc6b3](https://github.com/Finch-API/finch-api-python/commit/69bc6b37c22d9eee74966abb4532e161f321ec25))
* point to github repo instead of email contact ([#18](https://github.com/Finch-API/finch-api-python/issues/18)) ([8f21f60](https://github.com/Finch-API/finch-api-python/commit/8f21f60f0c3804e235b38d8409e78bd0b7ac8874))
* **readme:** add note about updating the default version header ([#25](https://github.com/Finch-API/finch-api-python/issues/25)) ([337afec](https://github.com/Finch-API/finch-api-python/commit/337afec18c51b9f0848d3b86ce3ac48dca4641ec))
* **readme:** fix main example snippet ([#23](https://github.com/Finch-API/finch-api-python/issues/23)) ([fb47b35](https://github.com/Finch-API/finch-api-python/commit/fb47b35fd75750d87f1ca168edf105605c4b8842))
* **readme:** update main example ([#21](https://github.com/Finch-API/finch-api-python/issues/21)) ([b15646e](https://github.com/Finch-API/finch-api-python/commit/b15646eeb8eea8d0282a4fa9f5346bf1186d30f2))


### Chores

* **deps:** update certifi ([#27](https://github.com/Finch-API/finch-api-python/issues/27)) ([14d2b06](https://github.com/Finch-API/finch-api-python/commit/14d2b06c5c04b76d0b7ee31da08cc43f9e7e682c))
* **internal:** add empty request preparation method ([#13](https://github.com/Finch-API/finch-api-python/issues/13)) ([601c6ec](https://github.com/Finch-API/finch-api-python/commit/601c6ec23b234a3dfc8b446fb45de8f02721d2d9))
* **internal:** add overloads to `client.get` for streaming ([#19](https://github.com/Finch-API/finch-api-python/issues/19)) ([c1ccaf2](https://github.com/Finch-API/finch-api-python/commit/c1ccaf21fd92a2e8b25d0a863b9955ddc95d5e6c))
* **internal:** add tests for base url handling ([#9](https://github.com/Finch-API/finch-api-python/issues/9)) ([0393cbf](https://github.com/Finch-API/finch-api-python/commit/0393cbfc2b142c41f738de3c49a2585bcd86b7cc))
* **internal:** fix bug with transform utility & key aliases ([#7](https://github.com/Finch-API/finch-api-python/issues/7)) ([c19eb86](https://github.com/Finch-API/finch-api-python/commit/c19eb86f95e099605037b11d9f4dfd992f59bbe0))
* **internal:** fix workflow comment url ([#8](https://github.com/Finch-API/finch-api-python/issues/8)) ([543c6f9](https://github.com/Finch-API/finch-api-python/commit/543c6f997c312813941ffd85d1609ab0d8b7b56c))
* **internal:** improve internal test helper ([#16](https://github.com/Finch-API/finch-api-python/issues/16)) ([a535336](https://github.com/Finch-API/finch-api-python/commit/a535336342c2117d80bc194dd2d48fa45b0225c8))
* **internal:** minor formatting change ([#12](https://github.com/Finch-API/finch-api-python/issues/12)) ([d2610d9](https://github.com/Finch-API/finch-api-python/commit/d2610d9e581abae6f5550bcae48c6964b6048bd5))
* **internal:** restructure core streaming implementation ([#14](https://github.com/Finch-API/finch-api-python/issues/14)) ([5c4a4dd](https://github.com/Finch-API/finch-api-python/commit/5c4a4ddfd26f0d4daa9e653a5cb38b8df9a5663d))
* **internal:** update changelog config ([#5](https://github.com/Finch-API/finch-api-python/issues/5)) ([4c885cf](https://github.com/Finch-API/finch-api-python/commit/4c885cf3a663adf522861b97a25a24971e5f60b7))
* **internal:** update lock file ([#10](https://github.com/Finch-API/finch-api-python/issues/10)) ([11b2ebb](https://github.com/Finch-API/finch-api-python/commit/11b2ebb3408a2e5dbe4e963209b39e2e1f77888c))
* **internal:** update lock file ([#34](https://github.com/Finch-API/finch-api-python/issues/34)) ([772aac0](https://github.com/Finch-API/finch-api-python/commit/772aac00765de0aa0caa1499742ef782ac836a17))

## [0.0.2](https://github.com/Finch-API/finch-api-python/compare/v0.0.1...v0.0.2) (2023-05-08)


### Features

* initial commit ([#1](https://github.com/Finch-API/finch-api-python/issues/1)) ([#2](https://github.com/Finch-API/finch-api-python/issues/2)) ([b64fff9](https://github.com/Finch-API/finch-api-python/commit/b64fff957b170f2719dd14ae5e3987813e9355dd))
