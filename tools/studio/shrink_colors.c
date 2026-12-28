/* Makes a shape lighter and keeps the borders between its colors. Used by pack_crowd.py, which compiles it:
   gcc -O3 -shared -fPIC -o shrink_colors.so shrink_colors.c -lm
   Quadric edge collapse (Garland and Heckbert). Every face has a color number; an edge between two colors, or an open edge, is held in place by an extra wall. */
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct { double q[10]; } Q;
typedef struct { double c; int a, b, sa, sb; double p[3]; } H;
static H *h; static int hn, hm;
static void push(H e) { if (hn == hm) { hm = hm ? hm * 2 : 4096; h = realloc(h, hm * sizeof(H)); } int i = hn++; while (i) { int p = (i - 1) / 2; if (h[p].c <= e.c) break; h[i] = h[p]; i = p; } h[i] = e; }
static H pop(void) { H r = h[0], e = h[--hn]; int i = 0; for (;;) { int k = 2 * i + 1; if (k >= hn) break; if (k + 1 < hn && h[k + 1].c < h[k].c) k++; if (h[k].c >= e.c) break; h[i] = h[k]; i = k; } if (hn) h[i] = e; return r; }
static void plane(Q *q, const double *n, double d, double w) { double v[4] = {n[0], n[1], n[2], d}; int k = 0; for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) q->q[k++] += w * v[i] * v[j]; }
static double err(const Q *q, const double *p) { double x = p[0], y = p[1], z = p[2]; const double *m = q->q; return m[0]*x*x + 2*m[1]*x*y + 2*m[2]*x*z + 2*m[3]*x + m[4]*y*y + 2*m[5]*y*z + 2*m[6]*y + m[7]*z*z + 2*m[8]*z + m[9]; }
static void sub(double *r, const double *a, const double *b) { for (int i = 0; i < 3; i++) r[i] = a[i] - b[i]; }
static void cross(double *r, const double *a, const double *b) { r[0] = a[1]*b[2]-a[2]*b[1]; r[1] = a[2]*b[0]-a[0]*b[2]; r[2] = a[0]*b[1]-a[1]*b[0]; }
static double dot(const double *a, const double *b) { return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }
typedef struct { int *f, n, m; } L;
static void addf(L *l, int f) { if (l->n == l->m) { l->m = l->m ? l->m * 2 : 8; l->f = realloc(l->f, l->m * sizeof(int)); } l->f[l->n++] = f; }
static int has(const int *F, int f, int v) { return F[f*3] == v || F[f*3+1] == v || F[f*3+2] == v; }
static Q *qs; static double *V; static int *stamp;
static void best(int a, int b) { Q q = qs[a]; for (int i = 0; i < 10; i++) q.q[i] += qs[b].q[i]; const double *m = q.q; H e; e.a = a; e.b = b; e.sa = stamp[a]; e.sb = stamp[b]; double A = V[a*3], c = 1e300;
  double d = m[0]*(m[4]*m[7]-m[5]*m[5]) - m[1]*(m[1]*m[7]-m[5]*m[2]) + m[2]*(m[1]*m[5]-m[4]*m[2]); (void)A; double mid[3], len = 0; for (int i = 0; i < 3; i++) { mid[i] = (V[a*3+i] + V[b*3+i]) / 2; len += pow(V[a*3+i] - V[b*3+i], 2); }
  if (fabs(d) > 1e-12) { double x = -(m[3]*(m[4]*m[7]-m[5]*m[5]) - m[1]*(m[6]*m[7]-m[5]*m[8]) + m[2]*(m[6]*m[5]-m[4]*m[8])) / d, y = -(m[0]*(m[6]*m[7]-m[8]*m[5]) - m[3]*(m[1]*m[7]-m[5]*m[2]) + m[2]*(m[1]*m[8]-m[6]*m[2])) / d, z = -(m[0]*(m[4]*m[8]-m[5]*m[6]) - m[1]*(m[1]*m[8]-m[6]*m[2]) + m[3]*(m[1]*m[5]-m[4]*m[2])) / d; double p[3] = {x, y, z}, far = 0; for (int i = 0; i < 3; i++) far += pow(p[i] - mid[i], 2); if (far < len) { c = err(&q, p); memcpy(e.p, p, sizeof p); } }
  const double *t[3] = {mid, V + a*3, V + b*3}; for (int i = 0; i < 3; i++) { double k = err(&q, t[i]); if (k < c) { c = k; memcpy(e.p, t[i], 24); } }
  e.c = (c > 0 ? c : 0) + 1e-9 * len; push(e); }
/* v: points, f: corners, lab: the color of each face, wt: how much each color matters. Changes them in place and gives the number of faces left. */
int shrink(double *v, int nv, int *f, int *lab, int nf, const double *wt, int want) {
  V = v; hn = 0; qs = calloc(nv, sizeof(Q)); stamp = calloc(nv, sizeof(int)); L *l = calloc(nv, sizeof(L)); char *dead = calloc(nf, 1); int live = nf;
  for (int i = 0; i < nf; i++) for (int k = 0; k < 3; k++) addf(&l[f[i*3+k]], i);
  for (int i = 0; i < nf; i++) { double a[3], b[3], n[3]; sub(a, v+f[i*3+1]*3, v+f[i*3]*3); sub(b, v+f[i*3+2]*3, v+f[i*3]*3); cross(n, a, b); double s = sqrt(dot(n, n)); if (s < 1e-14) continue; for (int k = 0; k < 3; k++) n[k] /= s; for (int k = 0; k < 3; k++) plane(&qs[f[i*3+k]], n, -dot(n, v+f[i*3]*3), s * wt[lab[i]]);
    for (int k = 0; k < 3; k++) { int p = f[i*3+k], q = f[i*3+(k+1)%3], other = -1; for (int j = 0; j < l[p].n; j++) { int g = l[p].f[j]; if (g != i && has(f, g, q)) other = g; } if (other >= 0 && lab[other] == lab[i]) continue; double e[3], m[3]; sub(e, v+q*3, v+p*3); cross(m, e, n); double r = sqrt(dot(m, m)); if (r < 1e-14) continue; for (int j = 0; j < 3; j++) m[j] /= r; double w = dot(e, e) * 2 * (other < 0 ? wt[lab[i]] : fmax(wt[lab[i]], wt[lab[other]])); plane(&qs[p], m, -dot(m, v+p*3), w); plane(&qs[q], m, -dot(m, v+p*3), w); } }
  /* In rounds, from the smallest changes to the largest. A change that would fold the shape is left out, but not forever: a detail that is tiny
     compared with what is taken away now gives way after all. Otherwise buttons would stay and the body would go. */
  double limit = 1e-10; for (int round = 0; round < 90 && live > want; round++, limit *= 1.8) { hn = 0;
  for (int i = 0; i < nf; i++) if (!dead[i]) for (int k = 0; k < 3; k++) { int a = f[i*3+k], b = f[i*3+(k+1)%3]; int first = 1; for (int j = 0; j < l[a].n; j++) if (l[a].f[j] < i && !dead[l[a].f[j]] && has(f, l[a].f[j], b)) first = 0; if (first) best(a, b); }
  while (live > want && hn && h[0].c <= limit) { H e = pop(); int a = e.a, b = e.b, force = e.c * 40 < limit; if (stamp[a] != e.sa || stamp[b] != e.sb) continue; int bad = 0, shared = 0, common = 0;
    for (int s = 0; s < 2 && !bad; s++) { int u = s ? b : a, o = s ? a : b; for (int j = 0; j < l[u].n; j++) { int g = l[u].f[j]; if (dead[g]) continue; if (has(f, g, o)) { shared += !s; continue; } double p[3][3], n0[3], n1[3], x[3], y[3]; for (int k = 0; k < 3; k++) memcpy(p[k], v+f[g*3+k]*3, 24); sub(x, p[1], p[0]); sub(y, p[2], p[0]); cross(n0, x, y); for (int k = 0; k < 3; k++) if (f[g*3+k] == u) memcpy(p[k], e.p, 24); sub(x, p[1], p[0]); sub(y, p[2], p[0]); cross(n1, x, y); double A = sqrt(dot(n0, n0)), B = sqrt(dot(n1, n1)); if (B < 1e-12 || dot(n0, n1) < .25 * A * B) { bad = 1; break; } } }
    if (bad && !force) continue; /* two faces may not end up back to back */
    for (int j = 0; j < l[a].n && common < 9; j++) { int g = l[a].f[j]; if (dead[g]) continue; for (int k = 0; k < 3; k++) { int w = f[g*3+k]; if (w == a || w == b) continue; int seen = 0; for (int q = 0; q < j; q++) if (!dead[l[a].f[q]] && has(f, l[a].f[q], w)) seen = 1; if (seen) continue; for (int q = 0; q < l[b].n; q++) if (!dead[l[b].f[q]] && has(f, l[b].f[q], w)) { common++; break; } } }
    if (common > shared && !force) continue;
    memcpy(v + a*3, e.p, 24); for (int i = 0; i < 10; i++) qs[a].q[i] += qs[b].q[i]; stamp[a]++; stamp[b] = -1;
    for (int j = 0; j < l[b].n; j++) { int g = l[b].f[j]; if (dead[g]) continue; if (has(f, g, a)) { dead[g] = 1; live--; continue; } for (int k = 0; k < 3; k++) if (f[g*3+k] == b) f[g*3+k] = a; addf(&l[a], g); }
    int n = 0; for (int j = 0; j < l[a].n; j++) if (!dead[l[a].f[j]]) l[a].f[n++] = l[a].f[j]; l[a].n = n;
    for (int j = 0; j < n; j++) for (int k = 0; k < 3; k++) { int w = f[l[a].f[j]*3+k]; if (w == a) continue; int first = 1; for (int q = 0; q < j; q++) if (has(f, l[a].f[q], w)) first = 0; if (first) best(a, w); } } }
  int n = 0; for (int i = 0; i < nf; i++) if (!dead[i]) { memmove(f + n*3, f + i*3, 12); lab[n++] = lab[i]; }
  for (int i = 0; i < nv; i++) free(l[i].f); free(l); free(dead); free(qs); free(stamp); return n; }
