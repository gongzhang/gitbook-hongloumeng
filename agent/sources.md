# 校对资料

## PDF 索引

文件位于 `agent/references/`，由 Git 忽略，可通过下载地址恢复。

| 本地文件名 | 下载地址 |
| --- | --- |
| `甲戌本-上海古籍1985.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e8%84%82%e7%a0%9a%e6%96%8b%e7%94%b2%e6%88%8c%e6%8a%84%e9%98%85%e5%86%8d%e8%af%84%e7%9f%b3%e5%a4%b4%e8%ae%b0%ef%bc%88%e9%bb%91%e7%99%bd%e5%bd%b1%e5%8d%b0%e7%89%88%ef%bc%89.%e4%b8%8a%e6%b5%b7%e5%8f%a4%e7%b1%8d%e5%87%ba%e7%89%88%e7%a4%be.1985%e5%b9%b4.pdf) |
| `甲戌本-彩色影印.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e8%84%82%e7%a0%9a%e6%96%8b%e9%87%8d%e8%af%84%e7%9f%b3%e5%a4%b4%e8%ae%b0.%e7%94%b2%e6%88%8c%e6%9c%ac%e5%bd%a9%e8%89%b2%e5%bd%b1%e5%8d%b0%e6%9c%ac.pdf) |
| `蒙古王府本-书目文献.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e8%92%99%e5%8f%a4%e7%8e%8b%e5%ba%9c%e6%9c%ac%e7%9f%b3%e5%a4%b4%e8%ae%b0.%e4%b9%a6%e7%9b%ae%e6%96%87%e7%8c%ae%e5%87%ba%e7%89%88%e7%a4%be.pdf) |
| `红楼梦版本异文考.pdf` | [下载](https://www.lhp.sdu.edu.cn/__local/2/91/7B/F30AFF0A14C851397C07B134DC8_248BBED6_DB361B.pdf)；《文史哲》2009 年第 3 期整期，孙柏录《〈红楼梦〉版本异文考》见 PDF 第 36–58 页 |
| `庚辰本-人民文学1975.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e8%84%82%e7%a0%9a%e6%96%8b%e9%87%8d%e8%af%84%e7%9f%b3%e5%a4%b4%e8%ae%b0(%e5%ba%9a%e8%be%b0%e6%9c%ac).%e4%ba%ba%e6%b0%91%e6%96%87%e5%ad%a6%e5%87%ba%e7%89%88%e7%a4%be.1975%e5%b9%b4.pdf) |
| `脂评汇校本-v3.1416.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e7%ba%a2%e6%a5%bc%e6%a2%a6%e8%84%82%e8%af%84%e6%b1%87%e6%a0%a1%e6%9c%ac%20v3.1416.pdf)；汇校整理本，用于辅助核对 |
| `程甲本-书目文献1992.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e7%a8%8b%e7%94%b2%e6%9c%ac%e7%ba%a2%e6%a5%bc%e6%a2%a6.%e4%b9%a6%e7%9b%ae%e6%96%87%e7%8c%ae%e5%87%ba%e7%89%88%e7%a4%be.1992%e5%b9%b4.pdf) |
| `程乙本-仓石本影印.pdf` | [下载](https://dl.jiangyu.org/blog/subject/%E7%BA%A2%E6%A5%BC%E6%A2%A6%E7%B3%BB%E5%88%97/%e7%a8%8b%e4%b9%99%e6%9c%ac%e7%ba%a2%e6%a5%bc%e6%a2%a6(%e4%bb%93%e7%9f%b3%e6%9c%ac)%e5%bd%b1%e5%8d%b0%e6%9c%ac.pdf) |

甲戌黑白本为上海古籍出版社 1985 年重印本，据 1962 年中华书局上海编辑所影印本重印；彩色本出版信息尚未确认。

## 查找方法

- 先按回次在《脂评汇校本》中查正文、汇批和校记，再到相应古本影印页核对字形与上下文；汇校本的版本简称见 PDF 第 6 页。
- 程甲、程乙影印 PDF 带逐回书签，可用 PyMuPDF 的 `get_toc()` 直接取得各回起始页，再向回末定位诗歌等段落。
- 页码统一用完整 PDF 页序，从 1 计数；《脂评汇校本》正文的 PDF 页序为书页码加 11。影印本按回目及前后文定位，遇到残缺、移录时结合汇校本查找。
- 原页辨字及版本取舍遵循 [校对规则](proofreading-rules.md)。需要交付具体核查依据时，注明文件名、PDF 页序与相关原文。

## 其他参考入口

- [高树伟《红楼梦靖藏本辨伪》附录 1.2](https://s.zhangyue.com/read?anchorId=&appId=474f391a&bid=13157271&cid=9&rentId=100899)：据毛国瑶辑抄笔记转录的靖本批语。
- [毛国瑶《靖本〈石头记〉批语辑录》](https://doosho.com/cn/124/81/3)：靖本批语转录，按条目查找。
