% Example 4.18 - series A -> R -> S
t  = [0 1 2 3 4 6 8 10 13 16 20 25 30]';
CA = [1 .811 .673 .552 .448 .303 .209 .140 .077 .044 .015 .011 0]';
CR = [0 .181 .301 .380 .440 .499 .495 .470 .389 .331 .242 .145 .093]';
CS = 1 - CA - CR;                           % invariant
ok = CA > 0.05;
G  = log(1./CA(ok));                        % Eq. (4.30)
k1 = (t(ok)'*G)/(t(ok)'*t(ok));
I  = cumtrapz(t, CR);                       % Eq. (4.41)
k2 = (I'*CS)/(I'*I);
tmax  = log(k2/k1)/(k2 - k1);
CRmax = (k1/k2)^(k2/(k2 - k1));
fprintf('k1 = %.3f, k2 = %.4f 1/min\n', k1, k2)
fprintf('t_max = %.1f min, CR,max = %.2f mol/L\n', tmax, CRmax)
