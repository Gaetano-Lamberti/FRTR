% Example 4.22 - Arrhenius parameters from two temperatures
R = 8.314;  T1 = 300;  T2 = 330;
k  = [0.483 0.952; 0.959 2.90];     % rows R1, R2: k(300), k(330)
hk = [0.005 0.012; 0.025 0.11];     % 95% half-widths
d  = 1/T1 - 1/T2;
Ea = R*log(k(:,2)./k(:,1))/d;                       % Eq. (3.18)
hE = R/d*sqrt((hk(:,1)./k(:,1)).^2 + (hk(:,2)./k(:,2)).^2);  % (4.46)
k0 = k(:,1).*exp(Ea/(R*T1));
for j = 1:2
    fprintf('R%d: Ea = %.1f +- %.1f kJ/mol, k0 = %.3g L/(mol min)\n', ...
            j, Ea(j)/1e3, hE(j)/1e3, k0(j))
end
