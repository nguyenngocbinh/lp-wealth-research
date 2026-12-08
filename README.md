# LP Wealth Research

Tài liệu nghiên cứu bằng tiếng Việt về wealth growth của liquidity providers (LP) trong automated market makers (AMM).

**Website:** https://nguyenngocbinh.github.io/lp-wealth-research/

## Nội dung

1. Giới thiệu bài toán LP wealth.
2. Nền tảng stochastic process, Brownian motion và GBM.
3. Mô hình wealth của LP và các giả định pool.
4. Khung suy luận giải tích bằng công thức Itô.
5. Mô phỏng Monte Carlo.
6. Brownian Bridge và sự kiện xảy ra giữa các bước thời gian.
7. Thiết kế thí nghiệm số và kiểm tra hội tụ.
8. Giới hạn mô hình và ứng dụng.
9. Tài liệu tham khảo.

## Chạy local

Cần cài Quarto CLI và Python 3.10+.

```bash
pip install -r requirements.txt
quarto preview
python -m src.simulation --paths 20000 --steps 252
```

## GitHub Pages

Workflow `.github/workflows/publish.yml` tự render website và deploy khi push vào nhánh `main`. Trong repository, chọn **Settings → Pages → Build and deployment → Source = GitHub Actions**.

## Nguồn gốc nghiên cứu

- Notebook: https://github.com/david-alexander-white/lp_wealth/blob/master/open_problem_solution.ipynb
- Repository: https://github.com/david-alexander-white/lp_wealth

**Lưu ý về tính chính xác:** nội dung diễn giải và mã trong `src/` là phần biên soạn/minh họa độc lập. Mã GBM không phải bản sao mô hình LP của notebook gốc. Chỉ nên ghi nhận kết quả định lượng là kết quả của tác giả sau khi đối chiếu trực tiếp notebook, helper modules, tham số và output tương ứng.

Tài liệu phục vụ mục đích học thuật, không phải khuyến nghị đầu tư.
