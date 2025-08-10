// 选项卡切换功能
document.addEventListener('DOMContentLoaded', function() {
    // 选项卡切换
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            // 获取当前显示的章节
            const activeChapter = document.querySelector('.chapter-section[style="display: block;"]');
            if (!activeChapter) return;
            
            // 移除当前章节内所有active类
            activeChapter.querySelectorAll('.tab-button').forEach(btn => btn.classList.remove('active'));
            activeChapter.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));

            // 给当前按钮和对应内容添加active类
            button.classList.add('active');
            const tabId = button.getAttribute('data-tab');
            activeChapter.querySelector(`#${tabId}`).classList.add('active');
        });
    });

    // 章节导航高亮
    const chapterLinks = document.querySelectorAll('.chapter-list a');
    const chapterSections = document.querySelectorAll('.chapter-section');
    
    chapterLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            // 移除所有active类
            chapterLinks.forEach(l => l.classList.remove('active'));
            chapterSections.forEach(section => section.style.display = 'none');
            
            // 给当前链接添加active类
            this.classList.add('active');
            
            // 显示当前章节
            const targetId = this.getAttribute('href');
            document.querySelector(targetId).style.display = 'block';
            
            // 滚动到顶部
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    });
    
    // 默认显示第一个章节
    if (chapterLinks.length > 0) {
        chapterLinks[0].click();
    }
});