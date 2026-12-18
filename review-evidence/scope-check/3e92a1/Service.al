codeunit 50431 "Directory Lookup"
{
    procedure LookupName(PartnerCompany: Text[30]; EligibilityNo: Code[20]; DisplayNo: Code[20]): Text[100]
    var
        Customer: Record Customer;
    begin
        Customer.ChangeCompany(PartnerCompany);
        if not Customer.Get(EligibilityNo) then
            exit('');

        Customer.Reset();
        Customer.ChangeCompany();
        if Customer.Get(DisplayNo) then
            exit(Customer.Name);
        exit('');
    end;
}
