#include "deli.hpp"
#include "kontrole.hpp"
int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    init_field(); check_hill();
    require(argc>=2,"Manjka ukaz");
    string cmd=argv[1];
    if (cmd=="pripravi") prepare(cin,cout);
    else if (cmd=="kontrola") {
        Batch batch;
        batch.tables=read_tables(cin);
        if (argc>2) {
            ifstream file(argv[2]);
            batch.load(file); batch.expand();
        }
        positive(batch.tables,argc>2?&batch:nullptr);
    }
    else if (cmd=="jedro") core(cin,cout);
    else if (cmd=="plan" || cmd=="deli") {
        require(argc==4,"Manjka vhod ali katalog");
        ifstream input(argv[2]),catalog(argv[3]);
        Batch batch;
        batch.tables=read_tables(input);
        batch.load(catalog);
        if (cmd=="plan") {batch.check_mass(); batch.emit(cout);}
        else parallel(batch,cin,cout);
    }
    else throw runtime_error("Nepoznan ukaz");
} catch (const exception& e) {
    cerr<<"NEODLOČENO | "<<e.what()<<'\n';
    return 2;
}
