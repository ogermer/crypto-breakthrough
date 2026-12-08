# Exposure model: E(t) = U(t) * A(t)
# U: share of systems not yet migrated (logistic decline); A: share of capable attackers / ease of attack (logistic rise)
import math
def logistic(t, t50, width):  # width = years from 10% to 90%
    k = 2*math.log(9)/width
    return 1/(1+math.exp(-k*(t-t50)))
T0 = 2026.93  # 8 Dec 2026
# attacker capability: states now (~0.1), rediscovery/leak median mid-2027, commoditised over ~1.5 years
def A(t, t50=2027.6, width=1.5, floor=0.1):
    return floor + (1-floor)*logistic(t, t50, width)
segments = {
 # name: (t50 of migration, 10->90 width in years, tail share never migrated)
 "Browser-facing Web PKI (forced by 15 Mar 2027)": (2027.0, 0.35, 0.01),
 "Non-browser TLS clients and APIs":               (2027.9, 2.5, 0.03),
 "Hybrid PQ key exchange on servers":              (2027.6, 2.5, 0.03),
 "Enterprise VPN, SSH, internal PKI":              (2028.6, 3.5, 0.05),
 "Embedded, OT, hardware roots of trust":          (2031.5, 6.0, 0.10),
}
print(f"{'segment':48} {'U@Mar27':>8} {'U@end27':>8} {'U@end28':>8} {'peak E':>7} {'peak at':>8} {'E>0.1 window':>18}")
for name,(t50,w,tail) in segments.items():
    U=lambda t: tail+(1-tail)*(1-logistic(t,t50,w))
    ts=[T0+i/120 for i in range(int(12*120))]  # 12 years, ~3-day steps
    E=[(t,U(t)*A(t)) for t in ts]
    pk=max(E,key=lambda x:x[1])
    win=[t for t,e in E if e>0.1]
    w_txt=f"{win[0]:.1f}-{win[-1]:.1f}" if win else "never >0.1"
    print(f"{name:48} {U(2027.2):8.2f} {U(2027.99):8.2f} {U(2028.99):8.2f} {pk[1]:7.2f} {pk[0]:8.1f} {w_txt:>18}")
print("A(t):", {y: round(A(y),2) for y in (2026.93, 2027.25, 2027.5, 2028.0, 2028.5, 2029.0)})
