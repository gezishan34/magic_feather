export class FormatUtil {
    static formatMemorySize(byteSize: number, fixed: number = 2): string {  //格式化字节数
        const units = ['B', 'KB', 'MB', 'GB', 'TB'];
        let index = 0;
        while (byteSize >= 1024 && index < units.length - 1) {
            byteSize /= 1024;
            index++;
        }
        return `${byteSize.toFixed(fixed)} ${units[index]}`;
    }
    static formatTime(time: string): string {  //格式化时间字符串
        return new Date(time).toLocaleDateString('zh-CN', {  //转化为：YYYY年mm月DD日 HH:MM
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }
}

export class FileUtil{
    /**
     * 以文本格式读取文件内容
     * @param file 要读取的文件
     * @param encoding 编码格式，默认UTF-8
     * @returns 文件内容字符串
     */
    static async readFileAsText(file: File, encoding: string = 'UTF-8'): Promise<string> {
        return new Promise<string>((resolve, reject) => {
            const reader = new FileReader();

            reader.onload = (event) => {
                if (event.target && event.target.result !== null) {
                    resolve(event.target.result as string);
                } else {
                    resolve('');
                }
            };

            reader.onerror = (error) => {
                reject(new Error(`文件读取失败: ${error}`));
            };

            reader.readAsText(file, encoding);
        });
    }
}