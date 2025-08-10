// 管理员后台交互功能
document.addEventListener('DOMContentLoaded', function() {
    // 添加章节模态框
    const addChapterBtn = document.getElementById('addChapterBtn');
    const addChapterModal = document.getElementById('addChapterModal');
    const closeModal = document.querySelector('.close');
    const cancelBtn = document.querySelector('.btn-cancel');

    if (addChapterBtn && addChapterModal) {
        addChapterBtn.addEventListener('click', function() {
            addChapterModal.style.display = 'flex';
        });

        closeModal.addEventListener('click', function() {
            addChapterModal.style.display = 'none';
        });

        cancelBtn.addEventListener('click', function() {
            addChapterModal.style.display = 'none';
        });

        // 点击模态框外部关闭
        window.addEventListener('click', function(event) {
            if (event.target === addChapterModal) {
                addChapterModal.style.display = 'none';
            }
        });
    }

    // 删除章节确认
    const deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('确定要删除这个章节吗？此操作不可恢复。')) {
                e.preventDefault();
            }
        });
    });

    // 初始化Sortable.js
    const chapterList = document.getElementById("chapter-sortable-list");
    if (chapterList) {
        new Sortable(chapterList, {
            animation: 150,
            ghostClass: "sortable-ghost"
        });
    }

    // 保存章节顺序
    const saveOrderBtn = document.getElementById("save-order-btn");
    if (saveOrderBtn) {
        saveOrderBtn.addEventListener("click", async function() {
            if (!chapterList) return;
            
            const chapterIds = Array.from(chapterList.children).map(li => parseInt(li.dataset.id));
            
            try {
                const response = await fetch("/update_chapter_order", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({ chapter_ids: chapterIds })
                });

                if (response.ok) {
                    alert("章节顺序已保存！");
                    location.reload(); // 重新加载页面以显示新顺序
                } else {
                    const errorData = await response.json();
                    alert("保存失败: " + errorData.error);
                }
            } catch (error) {
                alert("保存失败: " + error.message);
            }
        });
    }
});


