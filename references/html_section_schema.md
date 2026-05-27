# HTML Section Schema

Use this schema for a paper briefing card. Adapt class names to the host page if it already has equivalents.

```html
<div class="card paper-card">
    <div class="paper-venue">面试论文讲解 | arXiv 2024</div>
    <h3 class="paper-title">论文标题中文讲法</h3>
    <div class="paper-authors">Author A, Author B, Author C</div>

    <hr style="border:none; border-top:1px solid var(--border-color); margin: 1.5rem 0;">

    <div class="paper-grid">
        <div class="paper-section">
            <h5><i data-feather="help-circle" style="width:16px;"></i> 问题背景</h5>
            <p>定义任务、说明现实约束、指出为什么需要这篇论文。</p>
        </div>

        <div class="paper-section">
            <h5><i data-feather="book-open" style="width:16px;"></i> 相关工作与局限</h5>
            <ul class="academic-list">
                <li><strong>Baseline A：</strong>做法与局限。</li>
                <li><strong>Baseline B：</strong>做法与局限。</li>
            </ul>
        </div>

        <div class="paper-section">
            <h5><i data-feather="target" style="width:16px;"></i> 研究动机</h5>
            <ul class="academic-list">
                <li><strong>P1：</strong>问题与影响。</li>
                <li><strong>P2：</strong>问题与影响。</li>
            </ul>
        </div>

        <div class="paper-section">
            <h5><i data-feather="layers" style="width:16px;"></i> 方法</h5>
            <p><span class="highlight">A. Overview</span><br>完整框架概述。</p>
            <p><span class="highlight">B. Core Component</span><br>组件设计、动机、收益。</p>
        </div>

        <div class="paper-section">
            <h5><i data-feather="settings" style="width:16px;"></i> 实验设定</h5>
            <ul class="academic-list">
                <li><strong>RQ：</strong>列出论文研究问题。</li>
                <li><strong>数据集：</strong>说明数据集和任务设置。</li>
                <li><strong>指标：</strong>说明指标含义。</li>
                <li><strong>Baselines：</strong>说明对比方法。</li>
            </ul>
        </div>

        <div class="paper-section">
            <h5><i data-feather="bar-chart-2" style="width:16px;"></i> 实验与结果</h5>
            <div style="margin-bottom: 1.5rem;">
                <strong style="color: var(--primary-color); font-size: 1.05rem;">RQ1：问题标题？</strong>
                <ul class="academic-list" style="margin-top: 0.5rem; margin-bottom: 0.8rem;">
                    <li><strong>实验形式：</strong>对比什么。</li>
                    <li><strong>主要现象：</strong>关键数字。</li>
                    <li><strong>结果分析：</strong>为什么支持结论。</li>
                </ul>
                <!-- image frame and caption -->
            </div>
        </div>
    </div>
</div>
```

Use this image frame pattern unless the host page has another established pattern:

```html
<div style="margin-top: 8px; background: #fff; border: 1px solid #e0e0e0; border-radius: 6px; padding: 4px; transition: transform 0.2s; box-shadow: 0 2px 4px rgba(0,0,0,0.05);" onmouseover="this.style.transform='translateY(-2px)'" onmouseout="this.style.transform='translateY(0)'">
    <img src="./fig/paper-slug/main-results.png" alt="主实验结果" style="width: 100%; border-radius: 4px; display: block;">
</div>
<div style="font-size: 0.82rem; color: #666; margin-top: 0.4rem;">
    论文表 2：一句话说明这张表/图证明什么。
</div>
```
