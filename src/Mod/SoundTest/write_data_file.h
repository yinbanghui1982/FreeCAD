#ifndef WRITE_FILE_H
#define WRITE_FILE_H

#include <QFile>
#include <QCoreApplication>
#include <QString>
#include <QTextStream>

namespace SoundTest {

void write_data_file(QString file_name, QString str_file);

} // namespace SoundTest

#endif // WRITE_FILE_H