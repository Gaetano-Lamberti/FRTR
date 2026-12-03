% Example 4.21 - Ea from five temperatures: two-step vs one-step
R = 8.314;  Tref = 330;
T = [310 320 330 340 350]';
t = [0 2 5 10 15 20 30 45 60]';
C = [1 .981 .970 .939 .872 .898 .774 .707 .634     % CA, one column
     1 .971 .936 .834 .772 .689 .577 .390 .349     % per temperature
     1 .902 .752 .592 .446 .354 .205 .070 .057
     1 .757 .532 .296 .176 .034 .049 .006 .007
     1 .550 .224 .057 .010 .027 .000 .000 .004]';
k = zeros(5, 1);                       % two-step method
for j = 1:5
    ok = C(:,j) > 0.05;  G = -log(C(ok,j));
    k(j) = (t(ok)'*G)/(t(ok)'*t(ok));
end
P = polyfit(1./T, log(k), 1);
fprintf('two-step: Ea = %.1f kJ/mol\n', -P(1)*R/1e3)
% one-step: CA = exp(-k(T) t) fitted to all the data, p = [kref Ea]
kT  = @(p) p(1)*exp(-p(2)/R*(1./T' - 1/Tref));
res = @(p) reshape(exp(-t(2:end)*kT(p)) - C(2:end,:), [], 1);
opt = optimoptions('lsqnonlin', 'Algorithm', 'levenberg-marquardt');
[p, rn, ~, ~, ~, ~, J] = lsqnonlin(res, [0.05 8e4], [], [], opt);
s2 = rn/(numel(C(2:end,:)) - 2);  J = full(J);
hw = tinv(0.975, numel(C(2:end,:)) - 2)*sqrt(diag(s2*inv(J'*J)));
fprintf('one-step: kref = %.4f, Ea = %.1f +- %.1f kJ/mol\n', ...
        p(1), p(2)/1e3, hw(2)/1e3)
