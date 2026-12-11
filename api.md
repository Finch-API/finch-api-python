# Shared Types

```python
from finch.types import ConnectionStatusType, OperationSupport, OperationSupportMatrix, Paging
```

# Finch

Methods:

- <code>client.<a href="./src/finch/_client.py">get_auth_url</a>(\*args) -> str</code>
- <code>client.<a href="./src/finch/_client.py">with_access_token</a>(\*args) -> Self</code>

# AccessTokens

Types:

```python
from finch.types import CreateAccessTokenResponse
```

Methods:

- <code title="post /auth/token">client.access_tokens.<a href="./src/finch/resources/access_tokens.py">create</a>(\*\*<a href="src/finch/types/access_token_create_params.py">params</a>) -> <a href="./src/finch/types/create_access_token_response.py">CreateAccessTokenResponse</a></code>

# HRIS

Types:

```python
from finch.types import Income, Location, Money
```

## Company

Types:

```python
from finch.types.hris import Company
```

Methods:

- <code title="get /employer/company">client.hris.company.<a href="./src/finch/resources/hris/company.py">retrieve</a>(\*\*<a href="src/finch/types/hris/company_retrieve_params.py">params</a>) -> <a href="./src/finch/types/hris/company.py">Company</a></code>

## PayStatementItem

Types:

```python
from finch.types.hris import PayStatementItemListResponse
```

Methods:

- <code title="get /employer/pay-statement-item">client.hris.pay_statement_item.<a href="./src/finch/resources/hris/pay_statement_item/pay_statement_item.py">list</a>(\*\*<a href="src/finch/types/hris/pay_statement_item_list_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_item_list_response.py">SyncResponsesPage[PayStatementItemListResponse]</a></code>

### Rules

Types:

```python
from finch.types.hris.pay_statement_item import (
    RuleCreateResponse,
    RuleUpdateResponse,
    RuleListResponse,
    RuleDeleteResponse,
)
```

Methods:

- <code title="post /employer/pay-statement-item/rule">client.hris.pay_statement_item.rules.<a href="./src/finch/resources/hris/pay_statement_item/rules.py">create</a>(\*\*<a href="src/finch/types/hris/pay_statement_item/rule_create_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_item/rule_create_response.py">RuleCreateResponse</a></code>
- <code title="put /employer/pay-statement-item/rule/{rule_id}">client.hris.pay_statement_item.rules.<a href="./src/finch/resources/hris/pay_statement_item/rules.py">update</a>(rule_id, \*\*<a href="src/finch/types/hris/pay_statement_item/rule_update_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_item/rule_update_response.py">RuleUpdateResponse</a></code>
- <code title="get /employer/pay-statement-item/rule">client.hris.pay_statement_item.rules.<a href="./src/finch/resources/hris/pay_statement_item/rules.py">list</a>(\*\*<a href="src/finch/types/hris/pay_statement_item/rule_list_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_item/rule_list_response.py">SyncResponsesPage[RuleListResponse]</a></code>
- <code title="delete /employer/pay-statement-item/rule/{rule_id}">client.hris.pay_statement_item.rules.<a href="./src/finch/resources/hris/pay_statement_item/rules.py">delete</a>(rule_id, \*\*<a href="src/finch/types/hris/pay_statement_item/rule_delete_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_item/rule_delete_response.py">RuleDeleteResponse</a></code>

## Directory

Types:

```python
from finch.types.hris import IndividualInDirectory
```

Methods:

- <code title="get /employer/directory">client.hris.directory.<a href="./src/finch/resources/hris/directory.py">list</a>(\*\*<a href="src/finch/types/hris/directory_list_params.py">params</a>) -> <a href="./src/finch/types/hris/individual_in_directory.py">SyncIndividualsPage[IndividualInDirectory]</a></code>

## Individuals

Types:

```python
from finch.types.hris import Individual, IndividualResponse
```

Methods:

- <code title="post /employer/individual">client.hris.individuals.<a href="./src/finch/resources/hris/individuals.py">retrieve_many</a>(\*\*<a href="src/finch/types/hris/individual_retrieve_many_params.py">params</a>) -> <a href="./src/finch/types/hris/individual_response.py">SyncResponsesPage[IndividualResponse]</a></code>

## Employments

Types:

```python
from finch.types.hris import EmploymentData, EmploymentDataResponse
```

Methods:

- <code title="post /employer/employment">client.hris.employments.<a href="./src/finch/resources/hris/employments.py">retrieve_many</a>(\*\*<a href="src/finch/types/hris/employment_retrieve_many_params.py">params</a>) -> <a href="./src/finch/types/hris/employment_data_response.py">SyncResponsesPage[EmploymentDataResponse]</a></code>

## Payments

Types:

```python
from finch.types.hris import Payment
```

Methods:

- <code title="get /employer/payment">client.hris.payments.<a href="./src/finch/resources/hris/payments.py">list</a>(\*\*<a href="src/finch/types/hris/payment_list_params.py">params</a>) -> <a href="./src/finch/types/hris/payment.py">SyncSinglePage[Payment]</a></code>

## PayStatements

Types:

```python
from finch.types.hris import (
    PayStatement,
    PayStatementData,
    PayStatementDataSyncInProgress,
    PayStatementResponse,
)
```

Methods:

- <code title="post /employer/pay-statement">client.hris.pay_statements.<a href="./src/finch/resources/hris/pay_statements.py">retrieve_many</a>(\*\*<a href="src/finch/types/hris/pay_statement_retrieve_many_params.py">params</a>) -> <a href="./src/finch/types/hris/pay_statement_response.py">SyncResponsesPage[PayStatementResponse]</a></code>

## Documents

Types:

```python
from finch.types.hris import (
    DocumentResponse,
    W42005,
    W42020,
    DocumentListResponse,
    DocumentRetreiveResponse,
)
```

Methods:

- <code title="get /employer/documents">client.hris.documents.<a href="./src/finch/resources/hris/documents.py">list</a>(\*\*<a href="src/finch/types/hris/document_list_params.py">params</a>) -> <a href="./src/finch/types/hris/document_list_response.py">DocumentListResponse</a></code>
- <code title="get /employer/documents/{document_id}">client.hris.documents.<a href="./src/finch/resources/hris/documents.py">retreive</a>(document_id, \*\*<a href="src/finch/types/hris/document_retreive_params.py">params</a>) -> <a href="./src/finch/types/hris/document_retreive_response.py">DocumentRetreiveResponse</a></code>

## Benefits

Types:

```python
from finch.types.hris import (
    BenefitContribution,
    BenefitFeaturesAndOperations,
    BenefitFrequency,
    BenefitType,
    BenefitsSupport,
    CompanyBenefit,
    CreateCompanyBenefitsResponse,
    RegisterCompanyBenefitResponse,
    SupportPerBenefitType,
    SupportedBenefit,
    UpdateCompanyBenefitResponse,
    BenfitContribution,
)
```

Methods:

- <code title="post /employer/benefits">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">create</a>(\*\*<a href="src/finch/types/hris/benefit_create_params.py">params</a>) -> <a href="./src/finch/types/hris/create_company_benefits_response.py">CreateCompanyBenefitsResponse</a></code>
- <code title="get /employer/benefits/{benefit_id}">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">retrieve</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefit_retrieve_params.py">params</a>) -> <a href="./src/finch/types/hris/company_benefit.py">CompanyBenefit</a></code>
- <code title="post /employer/benefits/{benefit_id}">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">update</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefit_update_params.py">params</a>) -> <a href="./src/finch/types/hris/update_company_benefit_response.py">UpdateCompanyBenefitResponse</a></code>
- <code title="get /employer/benefits">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">list</a>(\*\*<a href="src/finch/types/hris/benefit_list_params.py">params</a>) -> <a href="./src/finch/types/hris/company_benefit.py">SyncSinglePage[CompanyBenefit]</a></code>
- <code title="get /employer/benefits/meta">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">list_supported_benefits</a>(\*\*<a href="src/finch/types/hris/benefit_list_supported_benefits_params.py">params</a>) -> <a href="./src/finch/types/hris/supported_benefit.py">SyncSinglePage[SupportedBenefit]</a></code>
- <code title="post /employer/benefits/register">client.hris.benefits.<a href="./src/finch/resources/hris/benefits/benefits.py">register</a>(\*\*<a href="src/finch/types/hris/benefit_register_params.py">params</a>) -> <a href="./src/finch/types/hris/register_company_benefit_response.py">RegisterCompanyBenefitResponse</a></code>

### Individuals

Types:

```python
from finch.types.hris.benefits import (
    EnrolledIndividualBenefitResponse,
    IndividualBenefit,
    UnenrolledIndividualBenefitResponse,
    IndividualEnrolledIDsResponse,
)
```

Methods:

- <code title="post /employer/benefits/{benefit_id}/individuals">client.hris.benefits.individuals.<a href="./src/finch/resources/hris/benefits/individuals.py">enroll_many</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefits/individual_enroll_many_params.py">params</a>) -> <a href="./src/finch/types/hris/benefits/enrolled_individual_benefit_response.py">EnrolledIndividualBenefitResponse</a></code>
- <code title="get /employer/benefits/{benefit_id}/enrolled">client.hris.benefits.individuals.<a href="./src/finch/resources/hris/benefits/individuals.py">enrolled_ids</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefits/individual_enrolled_ids_params.py">params</a>) -> <a href="./src/finch/types/hris/benefits/individual_enrolled_ids_response.py">IndividualEnrolledIDsResponse</a></code>
- <code title="get /employer/benefits/{benefit_id}/individuals">client.hris.benefits.individuals.<a href="./src/finch/resources/hris/benefits/individuals.py">retrieve_many_benefits</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefits/individual_retrieve_many_benefits_params.py">params</a>) -> <a href="./src/finch/types/hris/benefits/individual_benefit.py">SyncSinglePage[IndividualBenefit]</a></code>
- <code title="delete /employer/benefits/{benefit_id}/individuals">client.hris.benefits.individuals.<a href="./src/finch/resources/hris/benefits/individuals.py">unenroll_many</a>(benefit_id, \*\*<a href="src/finch/types/hris/benefits/individual_unenroll_many_params.py">params</a>) -> <a href="./src/finch/types/hris/benefits/unenrolled_individual_benefit_response.py">UnenrolledIndividualBenefitResponse</a></code>

# Providers

Types:

```python
from finch.types import Provider, ProviderListResponse
```

Methods:

- <code title="get /providers">client.providers.<a href="./src/finch/resources/providers.py">list</a>() -> <a href="./src/finch/types/provider_list_response.py">SyncSinglePage[ProviderListResponse]</a></code>

# Account

Types:

```python
from finch.types import DisconnectEntityResponse, DisconnectResponse, Introspection
```

Methods:

- <code title="post /disconnect">client.account.<a href="./src/finch/resources/account.py">disconnect</a>() -> <a href="./src/finch/types/disconnect_response.py">DisconnectResponse</a></code>
- <code title="post /disconnect-entity">client.account.<a href="./src/finch/resources/account.py">disconnect_entity</a>(\*\*<a href="src/finch/types/account_disconnect_entity_params.py">params</a>) -> <a href="./src/finch/types/disconnect_entity_response.py">DisconnectEntityResponse</a></code>
- <code title="get /introspect">client.account.<a href="./src/finch/resources/account.py">introspect</a>() -> <a href="./src/finch/types/introspection.py">Introspection</a></code>

# Webhooks

Types:

```python
from finch.types import (
    AccountUpdateEvent,
    BaseWebhookEvent,
    CompanyEvent,
    DirectoryEvent,
    EmploymentEvent,
    IndividualEvent,
    JobCompletionEvent,
    PayStatementEvent,
    PaymentEvent,
    WebhookEvent,
)
```

Methods:

- <code>client.webhooks.<a href="./src/finch/resources/webhooks.py">unwrap</a>(\*args) -> WebhookEvent</code>
- <code>client.webhooks.<a href="./src/finch/resources/webhooks.py">verify_signature</a>(\*args) -> None</code>

# RequestForwarding

Types:

```python
from finch.types import RequestForwardingForwardResponse
```

Methods:

- <code title="post /forward">client.request_forwarding.<a href="./src/finch/resources/request_forwarding.py">forward</a>(\*\*<a href="src/finch/types/request_forwarding_forward_params.py">params</a>) -> <a href="./src/finch/types/request_forwarding_forward_response.py">RequestForwardingForwardResponse</a></code>

# Jobs

## Automated

Types:

```python
from finch.types.jobs import AutomatedAsyncJob, AutomatedCreateResponse, AutomatedListResponse
```

Methods:

- <code title="post /jobs/automated">client.jobs.automated.<a href="./src/finch/resources/jobs/automated.py">create</a>(\*\*<a href="src/finch/types/jobs/automated_create_params.py">params</a>) -> <a href="./src/finch/types/jobs/automated_create_response.py">AutomatedCreateResponse</a></code>
- <code title="get /jobs/automated/{job_id}">client.jobs.automated.<a href="./src/finch/resources/jobs/automated.py">retrieve</a>(job_id, \*\*<a href="src/finch/types/jobs/automated_retrieve_params.py">params</a>) -> <a href="./src/finch/types/jobs/automated_async_job.py">AutomatedAsyncJob</a></code>
- <code title="get /jobs/automated">client.jobs.automated.<a href="./src/finch/resources/jobs/automated.py">list</a>(\*\*<a href="src/finch/types/jobs/automated_list_params.py">params</a>) -> <a href="./src/finch/types/jobs/automated_list_response.py">AutomatedListResponse</a></code>

## Manual

Types:

```python
from finch.types.jobs import ManualAsyncJob
```

Methods:

- <code title="get /jobs/manual/{job_id}">client.jobs.manual.<a href="./src/finch/resources/jobs/manual.py">retrieve</a>(job_id, \*\*<a href="src/finch/types/jobs/manual_retrieve_params.py">params</a>) -> <a href="./src/finch/types/jobs/manual_async_job.py">ManualAsyncJob</a></code>

# Sandbox

## Connections

Types:

```python
from finch.types.sandbox import ConnectionCreateResponse
```

Methods:

- <code title="post /sandbox/connections">client.sandbox.connections.<a href="./src/finch/resources/sandbox/connections/connections.py">create</a>(\*\*<a href="src/finch/types/sandbox/connection_create_params.py">params</a>) -> <a href="./src/finch/types/sandbox/connection_create_response.py">ConnectionCreateResponse</a></code>

### Accounts

Types:

```python
from finch.types.sandbox.connections import AccountCreateResponse, AccountUpdateResponse
```

Methods:

- <code title="post /sandbox/connections/accounts">client.sandbox.connections.accounts.<a href="./src/finch/resources/sandbox/connections/accounts.py">create</a>(\*\*<a href="src/finch/types/sandbox/connections/account_create_params.py">params</a>) -> <a href="./src/finch/types/sandbox/connections/account_create_response.py">AccountCreateResponse</a></code>
- <code title="put /sandbox/connections/accounts">client.sandbox.connections.accounts.<a href="./src/finch/resources/sandbox/connections/accounts.py">update</a>(\*\*<a href="src/finch/types/sandbox/connections/account_update_params.py">params</a>) -> <a href="./src/finch/types/sandbox/connections/account_update_response.py">AccountUpdateResponse</a></code>

## Company

Types:

```python
from finch.types.sandbox import CompanyUpdateResponse
```

Methods:

- <code title="put /sandbox/company">client.sandbox.company.<a href="./src/finch/resources/sandbox/company.py">update</a>(\*\*<a href="src/finch/types/sandbox/company_update_params.py">params</a>) -> <a href="./src/finch/types/sandbox/company_update_response.py">CompanyUpdateResponse</a></code>

## Directory

Types:

```python
from finch.types.sandbox import DirectoryCreateResponse
```

Methods:

- <code title="post /sandbox/directory">client.sandbox.directory.<a href="./src/finch/resources/sandbox/directory.py">create</a>(\*\*<a href="src/finch/types/sandbox/directory_create_params.py">params</a>) -> <a href="./src/finch/types/sandbox/directory_create_response.py">DirectoryCreateResponse</a></code>

## Individual

Types:

```python
from finch.types.sandbox import IndividualUpdateResponse
```

Methods:

- <code title="put /sandbox/individual/{individual_id}">client.sandbox.individual.<a href="./src/finch/resources/sandbox/individual.py">update</a>(individual_id, \*\*<a href="src/finch/types/sandbox/individual_update_params.py">params</a>) -> <a href="./src/finch/types/sandbox/individual_update_response.py">IndividualUpdateResponse</a></code>

## Employment

Types:

```python
from finch.types.sandbox import EmploymentUpdateResponse
```

Methods:

- <code title="put /sandbox/employment/{individual_id}">client.sandbox.employment.<a href="./src/finch/resources/sandbox/employment.py">update</a>(individual_id, \*\*<a href="src/finch/types/sandbox/employment_update_params.py">params</a>) -> <a href="./src/finch/types/sandbox/employment_update_response.py">EmploymentUpdateResponse</a></code>

## Payment

Types:

```python
from finch.types.sandbox import PaymentCreateResponse
```

Methods:

- <code title="post /sandbox/payment">client.sandbox.payment.<a href="./src/finch/resources/sandbox/payment.py">create</a>(\*\*<a href="src/finch/types/sandbox/payment_create_params.py">params</a>) -> <a href="./src/finch/types/sandbox/payment_create_response.py">PaymentCreateResponse</a></code>

## Jobs

Types:

```python
from finch.types.sandbox import JobCreateResponse
```

Methods:

- <code title="post /sandbox/jobs">client.sandbox.jobs.<a href="./src/finch/resources/sandbox/jobs/jobs.py">create</a>(\*\*<a href="src/finch/types/sandbox/job_create_params.py">params</a>) -> <a href="./src/finch/types/sandbox/job_create_response.py">JobCreateResponse</a></code>

### Configuration

Types:

```python
from finch.types.sandbox.jobs import SandboxJobConfiguration, ConfigurationRetrieveResponse
```

Methods:

- <code title="get /sandbox/jobs/configuration">client.sandbox.jobs.configuration.<a href="./src/finch/resources/sandbox/jobs/configuration.py">retrieve</a>(\*\*<a href="src/finch/types/sandbox/jobs/configuration_retrieve_params.py">params</a>) -> <a href="./src/finch/types/sandbox/jobs/configuration_retrieve_response.py">ConfigurationRetrieveResponse</a></code>
- <code title="put /sandbox/jobs/configuration">client.sandbox.jobs.configuration.<a href="./src/finch/resources/sandbox/jobs/configuration.py">update</a>(\*\*<a href="src/finch/types/sandbox/jobs/configuration_update_params.py">params</a>) -> <a href="./src/finch/types/sandbox/jobs/sandbox_job_configuration.py">SandboxJobConfiguration</a></code>

# Payroll

## PayGroups

Types:

```python
from finch.types.payroll import PayGroupRetrieveResponse, PayGroupListResponse
```

Methods:

- <code title="get /employer/pay-groups/{pay_group_id}">client.payroll.pay_groups.<a href="./src/finch/resources/payroll/pay_groups.py">retrieve</a>(pay_group_id, \*\*<a href="src/finch/types/payroll/pay_group_retrieve_params.py">params</a>) -> <a href="./src/finch/types/payroll/pay_group_retrieve_response.py">PayGroupRetrieveResponse</a></code>
- <code title="get /employer/pay-groups">client.payroll.pay_groups.<a href="./src/finch/resources/payroll/pay_groups.py">list</a>(\*\*<a href="src/finch/types/payroll/pay_group_list_params.py">params</a>) -> <a href="./src/finch/types/payroll/pay_group_list_response.py">SyncSinglePage[PayGroupListResponse]</a></code>

# Connect

## Sessions

Types:

```python
from finch.types.connect import SessionNewResponse, SessionReauthenticateResponse
```

Methods:

- <code title="post /connect/sessions">client.connect.sessions.<a href="./src/finch/resources/connect/sessions.py">new</a>(\*\*<a href="src/finch/types/connect/session_new_params.py">params</a>) -> <a href="./src/finch/types/connect/session_new_response.py">SessionNewResponse</a></code>
- <code title="post /connect/sessions/reauthenticate">client.connect.sessions.<a href="./src/finch/resources/connect/sessions.py">reauthenticate</a>(\*\*<a href="src/finch/types/connect/session_reauthenticate_params.py">params</a>) -> <a href="./src/finch/types/connect/session_reauthenticate_response.py">SessionReauthenticateResponse</a></code>
