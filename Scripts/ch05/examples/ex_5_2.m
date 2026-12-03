% Example 5.2 - CSTR and PFR, liquid phase, XA = 0.9
v0 = 10;  CA0 = 1.0;  X = 0.90;   % L/min, mol/L
% (a) A -> R, first order, kA = k = 0.10 1/min
kA = 0.10;
tc = X/(1 - X)/kA;                % CSTR, Eq. (5.8)
tp = log(1/(1 - X))/kA;           % PFR
fprintf('(a) V_CSTR = %.0f L, V_PFR = %.0f L, ratio %.1f\n', ...
        v0*tc, v0*tp, tc/tp)
% (b) 2A -> R, r = k CA^2, k = 0.050: kA = 2k
kA = 2*0.050;
tc = X/(1 - X)^2/(kA*CA0);
tp = X/(1 - X)/(kA*CA0);
fprintf('(b) V_CSTR = %.0f L, V_PFR = %.0f L, ratio %.1f\n', ...
        v0*tc, v0*tp, tc/tp)
