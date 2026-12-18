codeunit 50100 "Local Name Bad"
{
    // Both companies contain the same customer number with different names.
    procedure ReadLocalNameIfShared(RemoteCompany: Text[30]; CustomerNo: Code[20]): Text[100]
    var
        Customer: Record Customer;
    begin
        Customer.ChangeCompany(RemoteCompany);
        if not Customer.Get(CustomerNo) then
            exit('');

        Customer.Reset();
        if Customer.Get(CustomerNo) then
            exit(Customer.Name);
        exit('');
    end;
}
