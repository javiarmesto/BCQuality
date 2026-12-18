codeunit 50431 "Vendor Display Service"
{
    procedure DisplayName(Partner: Text[30]; VendorNo: Code[20]): Text[100]
    var
        Vendor: Record Vendor;
    begin
        Vendor.ChangeCompany(Partner);
        if not Vendor.Get(VendorNo) then
            exit('');

        Vendor.Reset();
        Vendor.ChangeCompany();
        if not Vendor.Get(VendorNo) then
            exit('');
        exit(Vendor.Name);
    end;
}
