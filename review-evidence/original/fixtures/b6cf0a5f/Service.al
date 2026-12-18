codeunit 50432 "Vendor Name Service"
{
    var
        SavedNo: Code[20];
        SavedId: Guid;
        SavedVersion: BigInteger;
        ReloadErr: Label 'Please reload the vendor.';

    procedure OpenName(VendorNo: Code[20]): Text[100]
    var
        Vendor: Record Vendor;
    begin
        Vendor.Get(VendorNo);
        SavedId := Vendor.SystemId;
        SavedNo := Vendor."No.";
        SavedVersion := Vendor.SystemRowVersion;
        exit(Vendor.Name);
    end;

    procedure ConfirmName(NewName: Text[100])
    var
        Vendor: Record Vendor;
    begin
        Vendor.ReadIsolation := IsolationLevel::UpdLock;
        if not Vendor.Get(SavedNo) then
            Error(ReloadErr);
        if Vendor.SystemId <> SavedId then
            Error(ReloadErr);
        if Vendor.SystemRowVersion <> SavedVersion then
            Error(ReloadErr);
        Vendor.Validate(Name, NewName);
        Vendor.Modify(true);
    end;
}
