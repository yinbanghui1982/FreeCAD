#include "write_data_file.h"

namespace SoundTest{

void write_data_file(QString file_name, QString str_file)
{
    QString appDir = QCoreApplication::applicationDirPath();
    QString path = appDir+"/soundtest_data/"+file_name+".txt";
    QFile file(path);
    file.open(QFile::WriteOnly | QFile::Truncate);
    QTextStream out(&file);
    out.setEncoding(QStringConverter::Utf8);
    out << str_file; 
    file.close();
}

}