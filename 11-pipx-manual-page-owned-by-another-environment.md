# 11 — pipx: a manual page is reported available while its link belongs to another environment

**Project** pypa/pipx  
**State** fixed, merged 17 Dec 2026 via PR 2765, merge commit c1f07087

- [Issue 2764](https://github.com/pypa/pipx/issues/2764) — open
- [Pull request 2765](https://github.com/pypa/pipx/pull/2765) — merged 17 Dec 2026, merge commit `c1f07087`; maintainer had pushed d2f08ba onto the branch

## Symptom

Installing the same package twice, once with --suffix, reports the second environment's manual page as available while the exposed link still points into the first environment.

## Smallest failing case

```console
$ export PIPX_HOME=/tmp/px/home PIPX_BIN_DIR=/tmp/px/bin PIPX_MAN_DIR=/tmp/px/man
$ pipx install pycowsay
$ pipx install --suffix=@1 pycowsay
  These manual pages are now available
    - man6/pycowsay.6
$ pipx list
   package pycowsay 0.0.0.2 (pycowsay@1)
    - man6/pycowsay.6 (symlink missing or pointing to unexpected location)
```

## Root cause

pip hardlinks the page into a shared cache, so two environments end up with the same inode. Comparing inodes makes the two copies look like one file.

## Fix

Compare exposed paths rather than inodes, and take only the first link target: under the uv backend the environment's own file links on into uv's cache, so resolving both sides would answer same-file again.

## Notes

The maintainer took the patch, rewrote the test and corrected the first-hop mistake on the branch, then merged it as PR 2765 on 17 Dec 2026 (merge commit c1f07087). The version that landed is better than the one proposed, and it landed: earlier drafts of this entry called the rewrite "a stronger outcome than a merge", which was true only while the pull request was open. The uninstall side is still open.

Released in pipx 1.21.7 on 17 Dec 2026: `src/pipx/commands/common.py` at that tag carries the same `_summary_source_matches` code as `main`, so the published release has the fix.

---

## بالعربي

**العَرَض** لو نفس الباكدج اتعمل install مرتين، واحدة بـ--suffix، بيقول إن man page التانية متاحة بينما اللينك لسه جوه البيئة الأولى.

**السبب** pip بيعمل hardlink للصفحة في كاش مشترك، فالبيئتين بيبقى لهم نفس الـinode، والمقارنة بالـinode بتخلي النسختين يبانوا ملف واحد.

**الإصلاح** المقارنة بالمسارات لا بالـinode، وأول هدف لينك بس: في uv ملف البيئة بيلينك على الكاش، فحل الطرفين هيرجع same-file تاني.

**الحالة** اتصلّح واتدمج ١٧ ديسمبر عبر PR ٢٧٦٥ (merge commit c1f07087). المشرف أخد الباتش وأعاد كتابة التست وصحح غلطة أول لينك قبل الدمج، فاللي دخل أحسن من اللي اتقترح. النسخة القديمة من المدخل كانت بتقول إن التصحيح «أقوى من merge»، وده كان صح وقت ما الـPR كان مفتوح بس.

**الإصدار** نزل في pipx 1.21.7 يوم ١٧ ديسمبر ٢٠٢٦: ملف `common.py` في التاج ده فيه نفس الكود اللي على `main`، يعني الإصدار المنشور فيه التصحيح.
